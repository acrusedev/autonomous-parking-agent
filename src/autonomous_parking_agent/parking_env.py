"""Gymnasium environment for the first sensor-based CARLA parking experiments."""

from __future__ import annotations

from dataclasses import dataclass
import math
from queue import Empty, Queue
from typing import TYPE_CHECKING, Any

import carla
import gymnasium as gym
from gymnasium import spaces
import numpy as np
from numpy.typing import NDArray

from autonomous_parking_agent.control import (
    DirectionAdapter,
    InvalidActionError,
    SemanticAction,
)
from autonomous_parking_agent.lidar import EgoLidar
from autonomous_parking_agent.observation.observation_space import (
    LIDAR_HEIGHT_BANDS,
    LIDAR_SECTORS,
    ObservationSpace,
)
from autonomous_parking_agent.parking_sensors import (
    PARKING_DIRECTIONS,
    ParkingSensors,
)
from autonomous_parking_agent.world_generator import Generator, World
from autonomous_parking_agent.world_generator.generator import (
    ParkingScenario,
    ParkingSpace,
)

if TYPE_CHECKING:
    from autonomous_parking_agent.lidar_cloud_preview import LidarCloudPreview

FloatArray = NDArray[np.float32]


@dataclass(frozen=True, slots=True)
class ParkingEnvConfig:
    """Timing, success and reward parameters for a comparable experiment."""

    physics_step_seconds: float = 0.05
    physics_steps_per_action: int = 2
    episode_seconds: float = 120.0
    parking_margin_m: float = 0.15
    success_angle_degrees: float = 5.0
    success_speed_mps: float = 0.1
    success_hold_seconds: float = 1.0
    time_penalty: float = -0.01
    success_reward: float = 100.0
    collision_penalty: float = -100.0
    shaping_gamma: float = 0.9967
    potential_distance_scale_m: float = 250.0
    potential_distance_weight: float = 20.0
    potential_near_weight: float = 10.0
    potential_near_scale_m: float = 3.0
    telemetry_speed_scale_mps: float = 10.0
    telemetry_yaw_rate_scale_rps: float = math.pi

    def __post_init__(self) -> None:
        finite_values = (
            self.physics_step_seconds,
            self.episode_seconds,
            self.parking_margin_m,
            self.success_angle_degrees,
            self.success_speed_mps,
            self.success_hold_seconds,
            self.time_penalty,
            self.success_reward,
            self.collision_penalty,
            self.shaping_gamma,
            self.potential_distance_scale_m,
            self.potential_distance_weight,
            self.potential_near_weight,
            self.potential_near_scale_m,
            self.telemetry_speed_scale_mps,
            self.telemetry_yaw_rate_scale_rps,
        )
        if not all(math.isfinite(value) for value in finite_values):
            raise ValueError("Parking environment configuration must be finite")
        if self.physics_step_seconds <= 0.0:
            raise ValueError("physics_step_seconds must be positive")
        if self.physics_steps_per_action <= 0:
            raise ValueError("physics_steps_per_action must be positive")
        if self.episode_seconds <= 0.0:
            raise ValueError("episode_seconds must be positive")
        if self.parking_margin_m < 0.0:
            raise ValueError("parking_margin_m must be non-negative")
        if not 0.0 <= self.success_angle_degrees <= 180.0:
            raise ValueError("success_angle_degrees must be in [0, 180]")
        if self.success_speed_mps < 0.0 or self.success_hold_seconds <= 0.0:
            raise ValueError("Success speed and hold time must be positive")
        if not 0.0 <= self.shaping_gamma <= 1.0:
            raise ValueError("shaping_gamma must be in [0, 1]")
        if (
            self.potential_distance_scale_m <= 0.0
            or self.potential_near_scale_m <= 0.0
        ):
            raise ValueError("Potential distance scales must be positive")
        if (
            self.potential_distance_weight < 0.0
            or self.potential_near_weight < 0.0
        ):
            raise ValueError("Potential weights must be non-negative")
        if (
            self.telemetry_speed_scale_mps <= 0.0
            or self.telemetry_yaw_rate_scale_rps <= 0.0
        ):
            raise ValueError("Telemetry normalization scales must be positive")

    @property
    def action_seconds(self) -> float:
        return self.physics_step_seconds * self.physics_steps_per_action

    @property
    def max_episode_steps(self) -> int:
        return math.ceil(self.episode_seconds / self.action_seconds)


def parking_potential(
    *,
    distance_m: float,
    yaw_error_degrees: float,
    config: ParkingEnvConfig,
) -> float:
    """Compute a bounded, non-negative shaping potential for ego pose.

    Keeping ``Phi(state) >= 0`` with ``Phi(terminal) = 0`` preserves the
    potential-based shaping contract without rewarding collisions or standing
    still far from the parking gap.
    """
    distance = max(0.0, distance_m)
    yaw_error_rad = min(
        math.pi,
        max(0.0, math.radians(abs(yaw_error_degrees))),
    )
    approach = config.potential_distance_weight * max(
        0.0, 1.0 - distance / config.potential_distance_scale_m
    )
    alignment = 1.0 - 0.5 * (yaw_error_rad / math.pi)
    near_goal = (
        config.potential_near_weight
        * math.exp(-distance / config.potential_near_scale_m)
        * alignment
    )
    return approach + near_goal


def compute_step_reward(
    *,
    previous_potential: float,
    current_potential: float,
    terminated: bool,
    success: bool,
    collision: bool,
    config: ParkingEnvConfig,
) -> tuple[float, dict[str, float], float]:
    """Return total step reward, logged components, and next stored potential."""
    next_potential = 0.0 if terminated else current_potential
    shaping = config.shaping_gamma * next_potential - previous_potential
    paid_success = success and not collision
    reward_components = {
        "time": config.time_penalty,
        "shaping": shaping,
        "success": config.success_reward if paid_success else 0.0,
        "collision": config.collision_penalty if collision else 0.0,
    }
    reward = float(sum(reward_components.values()))
    return reward, reward_components, next_potential


class _CollisionMonitor:
    """Own one event sensor and retain collision frame numbers."""

    def __init__(self, ego: carla.Vehicle) -> None:
        blueprint = ego.get_world().get_blueprint_library().find(
            "sensor.other.collision"
        )
        actor = ego.get_world().spawn_actor(
            blueprint,
            carla.Transform(),
            attach_to=ego,
            attachment_type=carla.AttachmentType.Rigid,
        )
        if not isinstance(actor, carla.Sensor):
            actor.destroy()
            raise TypeError("Collision blueprint did not spawn a sensor")
        self._sensor = actor
        self._events: Queue[carla.CollisionEvent] = Queue()
        try:
            self._sensor.listen(self._events.put)
        except BaseException:
            self.close()
            raise

    def collided_through(self, frame: int) -> bool:
        """Consume events up to ``frame`` and report whether one occurred."""
        collision = False
        future_events = []
        while True:
            try:
                event = self._events.get_nowait()
            except Empty:
                break
            if event.frame <= frame:
                collision = True
            else:
                future_events.append(event)
        for event in future_events:
            self._events.put(event)
        return collision

    def close(self) -> None:
        if self._sensor.is_alive:
            try:
                self._sensor.stop()
            finally:
                self._sensor.destroy()


class ParkingEnv(gym.Env[dict[str, FloatArray], FloatArray]):
    """One CARLA world controlled at 10 Hz through semantic pedal actions.

    Ground-truth gap geometry is used only for reward and success evaluation.
    It is deliberately absent from ``observation_space``. Infrastructure
    failures raise exceptions instead of becoming ordinary RL transitions.
    """

    metadata = {"render_modes": []}

    def __init__(
        self,
        *,
        host: str = "127.0.0.1",
        port: int = 2000,
        timeout_seconds: float = 120.0,
        config: ParkingEnvConfig | None = None,
        no_rendering_mode: bool = False,
    ) -> None:
        super().__init__()
        self.config = config or ParkingEnvConfig()
        if not math.isclose(
            self.config.physics_step_seconds,
            0.05,
            rel_tol=0.0,
            abs_tol=1e-9,
        ):
            raise ValueError("The current World wrapper is fixed to a 0.05 s step")

        self.action_space = spaces.Box(
            low=np.asarray((-1.0, 0.0, -1.0), dtype=np.float32),
            high=np.asarray((1.0, 1.0, 1.0), dtype=np.float32),
            dtype=np.float32,
        )
        self.observation_space = spaces.Dict(
            {
                "parking": spaces.Box(
                    0.0,
                    1.0,
                    shape=(len(PARKING_DIRECTIONS),),
                    dtype=np.float32,
                ),
                "lidar": spaces.Box(
                    0.0,
                    1.0,
                    shape=(LIDAR_HEIGHT_BANDS, LIDAR_SECTORS),
                    dtype=np.float32,
                ),
                "telemetry": spaces.Box(
                    -1.0,
                    1.0,
                    shape=(3,),
                    dtype=np.float32,
                ),
                "last_action": spaces.Box(
                    low=self.action_space.low.copy(),
                    high=self.action_space.high.copy(),
                    dtype=np.float32,
                ),
                "adapter": spaces.Box(
                    low=np.asarray(
                        (-1.0, -1.0, 0.0, 0.0, 0.0, -1.0),
                        dtype=np.float32,
                    ),
                    high=np.asarray(
                        (1.0, 1.0, 1.0, 1.0, 1.0, 1.0),
                        dtype=np.float32,
                    ),
                    dtype=np.float32,
                ),
            }
        )

        self._closed = False
        self._has_reset = False
        self._generator: Generator | None = None
        self._scenario: ParkingScenario | None = None
        self._lidar: EgoLidar | None = None
        self._collision: _CollisionMonitor | None = None
        self._lidar_preview: LidarCloudPreview | None = None
        self._last_lidar_scan: carla.LidarMeasurement | None = None
        self._last_action = np.zeros(3, dtype=np.float32)
        self._episode_step = 0
        self._success_hold_seconds = 0.0
        self._previous_potential = 0.0
        self._adapter = DirectionAdapter()

        self._no_rendering_mode = no_rendering_mode
        client = carla.Client(host, port)
        client.set_timeout(timeout_seconds)
        try:
            self._world_owner = World(
                client,
                no_rendering_mode=no_rendering_mode,
            )
        except UnicodeDecodeError as error:
            raise RuntimeError(
                f"Invalid CARLA response from {host}:{port}; restart the "
                "simulator and verify that this is its RPC port"
            ) from error
        try:
            self._world = self._world_owner.as_world()
            self._client_version = client.get_client_version()
            self._server_version = client.get_server_version()
            self._ego, self._initial_transform = self._spawn_ego(self._world)
            self._world_owner.enable_synchronous_mode()
        except BaseException:
            if hasattr(self, "_ego") and self._ego.is_alive:
                self._ego.destroy()
            self._world_owner.close()
            raise

    def reset(
        self,
        *,
        seed: int | None = None,
        options: dict[str, Any] | None = None,
    ) -> tuple[dict[str, FloatArray], dict[str, Any]]:
        """Create a deterministic scenario and return its first valid frame."""
        if self._closed:
            raise RuntimeError("Cannot reset a closed ParkingEnv")
        super().reset(seed=seed)
        self._close_sensors()
        if self._generator is not None:
            self._generator.close()
            self._generator = None

        self._adapter.reset()
        self._last_action.fill(0.0)
        self._episode_step = 0
        self._success_hold_seconds = 0.0
        self._stop_and_place_ego()

        requested_scenario_seed = (
            None if options is None else options.get("scenario_seed")
        )
        if requested_scenario_seed is None:
            scenario_seed = int(
                self.np_random.integers(0, 2**32, dtype=np.uint64)
            )
        else:
            scenario_seed = int(requested_scenario_seed)
            if not 0 <= scenario_seed < 2**32:
                raise ValueError("options['scenario_seed'] must be in [0, 2**32)")
        self._generator = Generator(self._world, seed=scenario_seed)
        try:
            self._scenario = self._generator.generate_scenario(self._ego)
            self._collision = _CollisionMonitor(self._ego)
            self._lidar = EgoLidar(self._ego)
            self._ego.apply_control(self._adapter.emergency_stop().as_carla())
            frame = self._world_owner.tick()
            scan = self._lidar.read(frame)
            self._last_lidar_scan = scan
            snapshot = self._snapshot_for(frame)
            if self._collision.collided_through(frame):
                raise RuntimeError("Generated scenario initially collides with ego")
            observation = self._observation(snapshot, scan)
            self._previous_potential = self._potential()
            self._has_reset = True
        except BaseException:
            self._close_sensors()
            self._generator.close()
            self._generator = None
            self._scenario = None
            raise

        return observation, {
            "scenario_seed": scenario_seed,
            "adapter_phase": self._adapter.snapshot.phase.value,
        }

    def step(
        self,
        action: FloatArray,
    ) -> tuple[dict[str, FloatArray], float, bool, bool, dict[str, Any]]:
        """Advance two physics frames for one policy decision."""
        if self._closed:
            raise RuntimeError("Cannot step a closed ParkingEnv")
        if not self._has_reset:
            raise RuntimeError("Call reset() before step()")
        if self._scenario is None or self._lidar is None or self._collision is None:
            raise RuntimeError("ParkingEnv lost episode resources")

        try:
            requested = SemanticAction.parse(action)
        except InvalidActionError:
            self._ego.apply_control(self._adapter.emergency_stop().as_carla())
            raise
        self._last_action = np.asarray(
            (
                requested.signed_throttle,
                requested.brake,
                requested.steer,
            ),
            dtype=np.float32,
        )

        collision = False
        success = False
        scan: carla.LidarMeasurement | None = None
        snapshot: carla.WorldSnapshot | None = None
        for _ in range(self.config.physics_steps_per_action):
            speed = self._speed_mps()
            executed = self._adapter.step(requested, speed_mps=speed)
            self._ego.apply_control(executed.as_carla())
            frame = self._world_owner.tick()
            scan = self._lidar.read(frame)
            self._last_lidar_scan = scan
            snapshot = self._snapshot_for(frame)
            collision = self._collision.collided_through(frame)
            if collision:
                break
            if self._parking_condition():
                self._success_hold_seconds += self.config.physics_step_seconds
            else:
                self._success_hold_seconds = 0.0
            success = (
                self._success_hold_seconds + 1e-9
                >= self.config.success_hold_seconds
            )
            if success:
                break

        if scan is None or snapshot is None:
            raise RuntimeError("ParkingEnv did not advance a CARLA frame")

        self._episode_step += 1
        terminated = collision or success
        truncated = (
            not terminated
            and self._episode_step >= self.config.max_episode_steps
        )
        observation = self._observation(snapshot, scan)

        current_potential = 0.0 if terminated else self._potential()
        reward, reward_components, self._previous_potential = compute_step_reward(
            previous_potential=self._previous_potential,
            current_potential=current_potential,
            terminated=terminated,
            success=success,
            collision=collision,
            config=self.config,
        )
        info = {
            "success": success,
            "collision": collision,
            "success_hold_seconds": self._success_hold_seconds,
            "adapter_phase": self._adapter.snapshot.phase.value,
            "executed_control": {
                "throttle": self._adapter.snapshot.last_control.throttle,
                "brake": self._adapter.snapshot.last_control.brake,
                "steer": self._adapter.snapshot.last_control.steer,
                "reverse": self._adapter.snapshot.last_control.reverse,
            },
            "reward_components": reward_components,
        }
        return observation, reward, terminated, truncated, info

    @property
    def runtime_info(self) -> dict[str, Any]:
        """Return reproducibility metadata without exposing scene ground truth."""
        return {
            "carla_client_version": self._client_version,
            "carla_server_version": self._server_version,
            "map": self._world.get_map().name,
            "no_rendering_mode": self._no_rendering_mode,
        }

    def close(self) -> None:
        """Destroy only resources owned by this environment."""
        if self._closed:
            return
        self._closed = True
        errors: list[BaseException] = []
        if self._lidar_preview is not None:
            try:
                self._lidar_preview.close()
            except BaseException as error:
                errors.append(error)
            self._lidar_preview = None
        try:
            self._close_sensors()
        except BaseException as error:
            errors.append(error)
        if self._generator is not None:
            try:
                self._generator.close()
            except BaseException as error:
                errors.append(error)
            self._generator = None
        try:
            if self._ego.is_alive:
                self._ego.apply_control(self._adapter.emergency_stop().as_carla())
                if not self._ego.destroy():
                    raise RuntimeError(f"Could not destroy ego vehicle {self._ego.id}")
        except BaseException as error:
            errors.append(error)
        try:
            self._world_owner.close()
        except BaseException as error:
            errors.append(error)
        if errors:
            raise ExceptionGroup("Could not fully close ParkingEnv", errors)

    def enable_lidar_preview(self) -> None:
        """Open a diagnostic 3D window for raw ego LiDAR returns."""
        if self._closed:
            raise RuntimeError("Cannot preview LiDAR from a closed ParkingEnv")
        if self._lidar_preview is None:
            from autonomous_parking_agent.lidar_cloud_preview import (
                LidarCloudPreview,
            )

            self._lidar_preview = LidarCloudPreview(self._ego)

    def update_lidar_preview(self) -> bool:
        """Refresh the LiDAR window and report whether it remains open."""
        if self._lidar_preview is None:
            raise RuntimeError("Call enable_lidar_preview() first")
        if self._last_lidar_scan is None:
            raise RuntimeError("Call reset() before updating the LiDAR preview")
        return self._lidar_preview.update(self._last_lidar_scan)

    def update_spectator(self) -> None:
        """Place the diagnostic spectator behind and above the ego vehicle."""
        if self._closed:
            raise RuntimeError("Cannot move the spectator of a closed ParkingEnv")
        transform = self._ego.get_transform()
        forward = transform.get_forward_vector()
        location = carla.Location(
            x=transform.location.x - 8.0 * forward.x,
            y=transform.location.y - 8.0 * forward.y,
            z=transform.location.z + 4.0,
        )
        rotation = carla.Rotation(
            pitch=-15.0,
            yaw=transform.rotation.yaw,
            roll=0.0,
        )
        self._world.get_spectator().set_transform(
            carla.Transform(location, rotation)
        )

    def _observation(
        self,
        snapshot: carla.WorldSnapshot,
        scan: carla.LidarMeasurement,
    ) -> dict[str, FloatArray]:
        parking = ParkingSensors(self._ego).read(snapshot)
        sensor_features = ObservationSpace(parking, scan, self._ego)
        velocity = self._ego.get_velocity()
        transform = self._ego.get_transform()
        forward = transform.get_forward_vector()
        right = transform.get_right_vector()
        angular_velocity = self._ego.get_angular_velocity()
        telemetry = np.asarray(
            (
                np.clip(
                    (
                        velocity.x * forward.x
                        + velocity.y * forward.y
                        + velocity.z * forward.z
                    )
                    / self.config.telemetry_speed_scale_mps,
                    -1.0,
                    1.0,
                ),
                np.clip(
                    (
                        velocity.x * right.x
                        + velocity.y * right.y
                        + velocity.z * right.z
                    )
                    / self.config.telemetry_speed_scale_mps,
                    -1.0,
                    1.0,
                ),
                np.clip(
                    math.radians(angular_velocity.z)
                    / self.config.telemetry_yaw_rate_scale_rps,
                    -1.0,
                    1.0,
                ),
            ),
            dtype=np.float32,
        )
        observation = {
            "parking": sensor_features.parking,
            "lidar": sensor_features.lidar,
            "telemetry": telemetry,
            "last_action": self._last_action.copy(),
            "adapter": self._adapter.snapshot.as_observation(),
        }
        if not self.observation_space.contains(observation):
            raise RuntimeError("CARLA produced an invalid parking observation")
        return observation

    def _parking_condition(self) -> bool:
        if self._scenario is None:
            raise RuntimeError("Cannot evaluate parking without a scenario")
        margin = self.config.parking_margin_m
        x_min = min(ParkingSpace.start.x, ParkingSpace.end.x) + margin
        x_max = max(ParkingSpace.start.x, ParkingSpace.end.x) - margin
        half_gap = self._scenario.gap_length / 2.0
        y_min = self._scenario.gap_center.y - half_gap + margin
        y_max = self._scenario.gap_center.y + half_gap - margin
        vertices = self._ego.bounding_box.get_world_vertices(
            self._ego.get_transform()
        )
        footprint_inside = all(
            x_min <= vertex.x <= x_max and y_min <= vertex.y <= y_max
            for vertex in vertices
        )
        yaw_error = abs(self._wrapped_degrees(
            self._ego.get_transform().rotation.yaw - 90.0
        ))
        return (
            footprint_inside
            and yaw_error <= self.config.success_angle_degrees
            and self._speed_mps() <= self.config.success_speed_mps
        )

    def _potential(self) -> float:
        if self._scenario is None:
            raise RuntimeError("Cannot calculate reward without a scenario")
        transform = self._ego.get_transform()
        distance = math.hypot(
            transform.location.x - self._scenario.gap_center.x,
            transform.location.y - self._scenario.gap_center.y,
        )
        yaw_error = abs(self._wrapped_degrees(transform.rotation.yaw - 90.0))
        return parking_potential(
            distance_m=distance,
            yaw_error_degrees=yaw_error,
            config=self.config,
        )

    def _speed_mps(self) -> float:
        velocity = self._ego.get_velocity()
        return math.sqrt(
            velocity.x**2 + velocity.y**2 + velocity.z**2
        )

    def _stop_and_place_ego(self) -> None:
        self._ego.apply_control(self._adapter.emergency_stop().as_carla())
        # Reset-only state clearing; policy actions never impose a target velocity.
        self._ego.set_target_velocity(carla.Vector3D())
        self._ego.set_target_angular_velocity(carla.Vector3D())
        self._ego.set_transform(self._initial_transform)

    def _snapshot_for(self, frame: int) -> carla.WorldSnapshot:
        snapshot = self._world.get_snapshot()
        if snapshot.frame != frame:
            raise RuntimeError(
                f"CARLA advanced to frame {snapshot.frame}, expected {frame}"
            )
        return snapshot

    def _close_sensors(self) -> None:
        errors = []
        self._last_lidar_scan = None
        if self._collision is not None:
            try:
                self._collision.close()
            except BaseException as error:
                errors.append(error)
            self._collision = None
        if self._lidar is not None:
            try:
                self._lidar.close()
            except BaseException as error:
                errors.append(error)
            self._lidar = None
        if errors:
            raise ExceptionGroup("Could not close parking sensors", errors)

    @staticmethod
    def _wrapped_degrees(angle: float) -> float:
        return (angle + 180.0) % 360.0 - 180.0

    @staticmethod
    def _spawn_ego(
        world: carla.World,
    ) -> tuple[carla.Vehicle, carla.Transform]:
        blueprint = world.get_blueprint_library().find("vehicle.tesla.model3")
        blueprint.set_attribute("role_name", "hero")
        waypoint = world.get_map().get_waypoint(
            carla.Location(190.0, -102.0, 0.0),
            lane_type=carla.LaneType.Driving,
        )
        if waypoint is None:
            raise RuntimeError("No driving lane at the ego start position")
        location = waypoint.transform.location
        transform = carla.Transform(
            carla.Location(location.x, location.y, location.z + 0.3),
            waypoint.transform.rotation,
        )
        actor = world.try_spawn_actor(blueprint, transform)
        if actor is None:
            raise RuntimeError("Could not spawn ego at the parking approach")
        if not isinstance(actor, carla.Vehicle):
            actor.destroy()
            raise TypeError("Ego blueprint did not spawn a vehicle")
        return actor, transform
