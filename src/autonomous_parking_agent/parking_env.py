"""Gymnasium environment for the first sensor-based CARLA parking experiments."""

from __future__ import annotations

from dataclasses import dataclass
import math
from queue import Empty, Queue
from typing import TYPE_CHECKING, Any, Iterable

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
from autonomous_parking_agent.world_generator import (
    DEFAULT_TOWN05_LANE,
    Generator,
    ParkingLane,
    ParkingScenario,
    World,
)

if TYPE_CHECKING:
    from autonomous_parking_agent.lidar_cloud_preview import LidarCloudPreview

FloatArray = NDArray[np.float32]
BACKGROUND_MODES = ("open", "walls", "random")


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
    hold_step_reward: float = 0.5
    success_reward: float = 100.0
    collision_penalty: float = -100.0
    shaping_gamma: float = 0.99
    potential_distance_scale_m: float = 250.0
    potential_distance_weight: float = 8.0
    potential_near_weight: float = 8.0
    potential_near_scale_m: float = 1.5
    pose_distance_weight: float = 0.28
    pose_distance_scale_m: float = 1.5
    pose_yaw_weight: float = 0.10
    pose_yaw_scale_m: float = 0.4
    pose_yaw_saturation_degrees: float = 45.0
    standstill_penalty: float = 0.03
    standstill_brake_penalty_weight: float = 0.05
    diagnostic_goal_observation: bool = False
    diagnostic_goal_scale_m: float = 20.0
    gap_extra_length_m: float = 2.0
    map_name: str = "Town05_Opt"
    lanes: tuple[ParkingLane, ...] = (DEFAULT_TOWN05_LANE,)
    background_mode: str = "random"
    obstacle_lateral_jitter_m: float = 0.0
    obstacle_yaw_jitter_degrees: float = 0.0
    ego_lateral_jitter_m: float = 0.0
    ego_yaw_jitter_degrees: float = 0.0
    approach_distance_min_m: float | None = None
    approach_distance_max_m: float | None = None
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
            self.hold_step_reward,
            self.success_reward,
            self.collision_penalty,
            self.shaping_gamma,
            self.potential_distance_scale_m,
            self.potential_distance_weight,
            self.potential_near_weight,
            self.potential_near_scale_m,
            self.pose_distance_weight,
            self.pose_distance_scale_m,
            self.pose_yaw_weight,
            self.pose_yaw_scale_m,
            self.pose_yaw_saturation_degrees,
            self.standstill_penalty,
            self.standstill_brake_penalty_weight,
            self.diagnostic_goal_scale_m,
            self.gap_extra_length_m,
            self.obstacle_lateral_jitter_m,
            self.obstacle_yaw_jitter_degrees,
            self.ego_lateral_jitter_m,
            self.ego_yaw_jitter_degrees,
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
        if self.hold_step_reward < 0.0:
            raise ValueError("hold_step_reward must be non-negative")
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
            self.pose_distance_scale_m <= 0.0
            or self.pose_yaw_scale_m <= 0.0
            or self.pose_yaw_saturation_degrees <= 0.0
        ):
            raise ValueError("Pose cost distance and yaw scales must be positive")
        if (
            self.pose_distance_weight < 0.0
            or self.pose_yaw_weight < 0.0
        ):
            raise ValueError("Pose cost weights must be non-negative")
        if self.standstill_penalty < 0.0:
            raise ValueError("standstill_penalty must be non-negative")
        if self.standstill_brake_penalty_weight < 0.0:
            raise ValueError("standstill_brake_penalty_weight must be non-negative")
        if self.diagnostic_goal_scale_m <= 0.0:
            raise ValueError("diagnostic_goal_scale_m must be positive")
        if self.gap_extra_length_m < 0.0:
            raise ValueError("gap_extra_length_m must be non-negative")
        if not self.map_name.strip():
            raise ValueError("map_name must not be empty")
        if not self.lanes:
            raise ValueError("lanes must contain at least one ParkingLane")
        for lane in self.lanes:
            if lane.map_name != self.map_name:
                raise ValueError(
                    f"Parking lane {lane.name!r} targets map {lane.map_name!r}, "
                    f"expected {self.map_name!r}"
                )
        if self.background_mode not in BACKGROUND_MODES:
            raise ValueError(
                f"background_mode must be one of {BACKGROUND_MODES}, "
                f"got {self.background_mode!r}"
            )
        if self.obstacle_lateral_jitter_m < 0.0:
            raise ValueError("obstacle_lateral_jitter_m must be non-negative")
        if not 0.0 <= self.obstacle_yaw_jitter_degrees <= 45.0:
            raise ValueError("obstacle_yaw_jitter_degrees must be in [0, 45]")
        if self.ego_lateral_jitter_m < 0.0:
            raise ValueError("ego_lateral_jitter_m must be non-negative")
        if not 0.0 <= self.ego_yaw_jitter_degrees <= 45.0:
            raise ValueError("ego_yaw_jitter_degrees must be in [0, 45]")
        if (self.approach_distance_min_m is None) != (
            self.approach_distance_max_m is None
        ):
            raise ValueError(
                "Set both approach_distance_min_m and approach_distance_max_m, "
                "or neither"
            )
        if (
            self.approach_distance_min_m is not None
            and self.approach_distance_max_m is not None
        ):
            if not (
                math.isfinite(self.approach_distance_min_m)
                and math.isfinite(self.approach_distance_max_m)
            ):
                raise ValueError("Approach distance bounds must be finite")
            if self.approach_distance_min_m < 0.0:
                raise ValueError("approach_distance_min_m must be non-negative")
            if self.approach_distance_max_m < self.approach_distance_min_m:
                raise ValueError(
                    "approach_distance_max_m must be >= approach_distance_min_m"
                )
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


def box_overshoot_distance(
    *,
    points_xy: Iterable[tuple[float, float]],
    x_min: float,
    x_max: float,
    y_min: float,
    y_max: float,
) -> float:
    """Return max Euclidean distance of points outside the parking rectangle.

    Equals ``0.0`` if and only if every point lies inside ``[x_min, x_max] x
    [y_min, y_max]``, directly tracking the worst protruding corner so partial
    bay entry does not dilute the reward gradient by half.
    """
    worst = -1.0
    for x, y in points_xy:
        dx = x_min - x if x < x_min else (x - x_max if x > x_max else 0.0)
        dy = y_min - y if y < y_min else (y - y_max if y > y_max else 0.0)
        distance = math.hypot(dx, dy)
        if distance > worst:
            worst = distance
    if worst < 0.0:
        raise ValueError("points_xy must not be empty")
    return worst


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
    yaw_gate = max(0.0, 1.0 - distance / config.pose_yaw_scale_m)
    yaw_fraction = min(
        1.0,
        max(0.0, abs(yaw_error_degrees)) / config.pose_yaw_saturation_degrees,
    )
    approach = config.potential_distance_weight * max(
        0.0, 1.0 - distance / config.potential_distance_scale_m
    )
    alignment = 1.0 - 0.6 * yaw_gate * yaw_fraction
    near_goal = (
        config.potential_near_weight
        * math.exp(-distance / config.potential_near_scale_m)
        * alignment
    )
    return approach + near_goal


def pose_penalty(
    *,
    distance_m: float,
    yaw_error_degrees: float,
    config: ParkingEnvConfig,
) -> float:
    """Return a non-positive step cost that shrinks smoothly as ego parks.

    Yaw alignment is gated to ``distance < pose_yaw_scale_m`` so turning from
    the driving lane toward the parking bay is never penalized, while crooked
    poses inside the bay are smoothly guided toward parallel alignment.
    """
    distance = max(0.0, distance_m)
    yaw_gate = max(0.0, 1.0 - distance / config.pose_yaw_scale_m)
    yaw_fraction = min(
        1.0,
        max(0.0, abs(yaw_error_degrees)) / config.pose_yaw_saturation_degrees,
    )
    distance_cost = distance / (distance + config.pose_distance_scale_m)
    alignment_cost = yaw_gate * yaw_fraction
    return -(
        config.pose_distance_weight * distance_cost
        + config.pose_yaw_weight * alignment_cost
    )


def standstill_brake_penalty(
    *,
    requested_brake: float,
    speed_mps: float,
    inside_goal: bool,
    config: ParkingEnvConfig,
) -> float:
    """Penalize standing still outside the parking rectangle.

    Combines a flat standstill cost (closing the adapter throttle/brake
    deadzone loophole) with a smooth brake term across ``brake in [0, 1]`` so
    SAC receives gradient both to release the brake and to resume moving.
    Returns ``0.0`` while moving or inside the parking box.
    """
    if inside_goal or speed_mps >= config.success_speed_mps:
        return 0.0
    return -(
        config.standstill_penalty
        + config.standstill_brake_penalty_weight * max(0.0, requested_brake)
    )


def select_approach_y(
    *,
    gap_center_y: float,
    street_start_y: float,
    approach_distance_m: float,
) -> float:
    """Compute the ego start Y coordinate without leaving the street start."""
    return max(street_start_y, gap_center_y - approach_distance_m)


def resolve_background_layers(
    *,
    mode: str,
    scenario_seed: int,
) -> tuple[bool, bool, bool]:
    """Return ``(walls, buildings, props)`` deterministically for a seed."""
    if mode == "open":
        return False, False, False
    if mode == "walls":
        return True, True, True
    if mode == "random":
        seed_int = int(scenario_seed)
        return (
            bool(seed_int & 1),
            bool((seed_int >> 1) & 1),
            bool((seed_int >> 2) & 1),
        )
    raise ValueError(
        f"background_mode must be one of {BACKGROUND_MODES}, got {mode!r}"
    )


def resolve_background_structures(
    *,
    mode: str,
    scenario_seed: int,
) -> bool:
    """Return whether any background structure layer is enabled for a seed."""
    return any(resolve_background_layers(mode=mode, scenario_seed=scenario_seed))


def background_layers_label(layers: tuple[bool, bool, bool]) -> str:
    """Format active ``(walls, buildings, props)`` flags for diagnostics."""
    names = tuple(
        name
        for name, active in zip(("walls", "buildings", "props"), layers)
        if active
    )
    return "+".join(names) if names else "open"


def select_lane(
    *,
    lanes: tuple[ParkingLane, ...],
    scenario_seed: int,
) -> ParkingLane:
    """Select one street deterministically without correlating with bits 0..2."""
    if not lanes:
        raise ValueError("lanes must not be empty")
    return lanes[(int(scenario_seed) >> 3) % len(lanes)]


def compute_step_reward(
    *,
    previous_potential: float,
    current_potential: float,
    pose_cost: float = 0.0,
    idle_brake_cost: float = 0.0,
    holding_goal: bool = False,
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
        "pose": 0.0 if terminated else pose_cost,
        "idle_brake": 0.0 if terminated else idle_brake_cost,
        "hold": (
            config.hold_step_reward
            if holding_goal and not terminated
            else 0.0
        ),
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
        observation_spaces: dict[str, spaces.Space[Any]] = {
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
        if self.config.diagnostic_goal_observation:
            observation_spaces["diagnostic_goal"] = spaces.Box(
                -1.0,
                1.0,
                shape=(4,),
                dtype=np.float32,
            )
        self.observation_space = spaces.Dict(observation_spaces)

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
        self._episode_background_label = "open"
        self._adapter = DirectionAdapter()

        self._no_rendering_mode = no_rendering_mode
        client = carla.Client(host, port)
        client.set_timeout(timeout_seconds)
        try:
            self._world_owner = World(
                client,
                map_name=self.config.map_name,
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
            self._ego, self._initial_transform = self._spawn_ego(
                self._world,
                self.config.lanes[0],
            )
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
        lane = select_lane(
            lanes=self.config.lanes,
            scenario_seed=scenario_seed,
        )
        desired_walls, desired_buildings, desired_props = resolve_background_layers(
            mode=self.config.background_mode,
            scenario_seed=scenario_seed,
        )
        active_layers = self._world_owner.set_background_layers(
            walls=desired_walls,
            buildings=desired_buildings,
            props=desired_props,
        )
        self._episode_background_label = background_layers_label(active_layers)
        scenario_rng = np.random.default_rng(scenario_seed)
        self._stop_and_place_ego(
            self._lane_transform(self._world, lane, lane.approach_start_s)
        )
        self._generator = Generator(self._world, seed=scenario_seed)
        try:
            self._scenario = self._generator.generate_scenario(
                self._ego,
                lane=lane,
                gap_extra_length_m=self.config.gap_extra_length_m,
                obstacle_lateral_jitter_m=self.config.obstacle_lateral_jitter_m,
                obstacle_yaw_jitter_degrees=self.config.obstacle_yaw_jitter_degrees,
            )
            if (
                self.config.approach_distance_min_m is not None
                and self.config.approach_distance_max_m is not None
            ):
                approach_distance = float(
                    scenario_rng.uniform(
                        self.config.approach_distance_min_m,
                        self.config.approach_distance_max_m,
                    )
                )
                spawn_s = lane.select_approach_s(
                    gap_center_s=self._scenario.gap_center_s,
                    approach_distance_m=approach_distance,
                )
            else:
                spawn_s = lane.approach_start_s
            ego_lateral_jitter = (
                float(
                    scenario_rng.uniform(
                        -self.config.ego_lateral_jitter_m,
                        self.config.ego_lateral_jitter_m,
                    )
                )
                if self.config.ego_lateral_jitter_m > 0.0
                else 0.0
            )
            ego_yaw_jitter = (
                float(
                    scenario_rng.uniform(
                        -self.config.ego_yaw_jitter_degrees,
                        self.config.ego_yaw_jitter_degrees,
                    )
                )
                if self.config.ego_yaw_jitter_degrees > 0.0
                else 0.0
            )
            self._stop_and_place_ego(
                self._lane_transform(
                    self._world,
                    lane,
                    spawn_s,
                    lateral_jitter_m=ego_lateral_jitter,
                    yaw_jitter_degrees=ego_yaw_jitter,
                )
            )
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
            "lane": lane.name,
            "background": self._episode_background_label,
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

        if terminated:
            current_potential = 0.0
            current_pose_cost = 0.0
            current_idle_brake_cost = 0.0
        else:
            distance_m, yaw_error_degrees = self._goal_pose_error()
            current_potential = parking_potential(
                distance_m=distance_m,
                yaw_error_degrees=yaw_error_degrees,
                config=self.config,
            )
            current_pose_cost = pose_penalty(
                distance_m=distance_m,
                yaw_error_degrees=yaw_error_degrees,
                config=self.config,
            )
            current_idle_brake_cost = standstill_brake_penalty(
                requested_brake=requested.brake,
                speed_mps=self._speed_mps(),
                inside_goal=self._footprint_inside_gap(),
                config=self.config,
            )
        reward, reward_components, self._previous_potential = compute_step_reward(
            previous_potential=self._previous_potential,
            current_potential=current_potential,
            pose_cost=current_pose_cost,
            idle_brake_cost=current_idle_brake_cost,
            holding_goal=self._success_hold_seconds > 0.0,
            terminated=terminated,
            success=success,
            collision=collision,
            config=self.config,
        )
        info = {
            "success": success,
            "collision": collision,
            "scenario_seed": self._scenario.seed,
            "lane": self._scenario.lane.name,
            "background": self._episode_background_label,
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
            "experiment_mode": (
                "diagnostic_goal"
                if self.config.diagnostic_goal_observation
                else "sensor_only"
            ),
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

    def parking_diagnostics(self) -> dict[str, float]:
        """Return end-of-episode pose breakdown for evaluation logs only."""
        if self._scenario is None:
            raise RuntimeError("Cannot diagnose parking without a scenario")
        s_min, s_max, l_min, l_max = self._parking_box_local_bounds()
        vertices = self._ego_local_vertices()
        s_values = [vertex[0] for vertex in vertices]
        l_values = [vertex[1] for vertex in vertices]
        _, yaw_error = self._goal_pose_error()
        return {
            "overshoot_s_back_m": max(0.0, s_min - min(s_values)),
            "overshoot_s_front_m": max(0.0, max(s_values) - s_max),
            "overshoot_l_left_m": max(0.0, l_min - min(l_values)),
            "overshoot_l_right_m": max(0.0, max(l_values) - l_max),
            "yaw_error_degrees": yaw_error,
            "speed_mps": self._speed_mps(),
        }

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
        if self.config.diagnostic_goal_observation:
            observation["diagnostic_goal"] = self._diagnostic_goal_observation(
                transform
            )
        if not self.observation_space.contains(observation):
            raise RuntimeError("CARLA produced an invalid parking observation")
        return observation

    def _diagnostic_goal_observation(
        self,
        transform: carla.Transform,
    ) -> FloatArray:
        if self._scenario is None:
            raise RuntimeError("Cannot build diagnostic goal without a scenario")
        forward = transform.get_forward_vector()
        right = transform.get_right_vector()
        dx = self._scenario.gap_center.x - transform.location.x
        dy = self._scenario.gap_center.y - transform.location.y
        rel_forward = (dx * forward.x + dy * forward.y) / self.config.diagnostic_goal_scale_m
        rel_right = (dx * right.x + dy * right.y) / self.config.diagnostic_goal_scale_m
        yaw_error_rad = math.radians(
            self._wrapped_degrees(
                transform.rotation.yaw - self._scenario.lane.yaw_degrees
            )
        )
        return np.asarray(
            (
                np.clip(rel_forward, -1.0, 1.0),
                np.clip(rel_right, -1.0, 1.0),
                math.sin(yaw_error_rad),
                math.cos(yaw_error_rad),
            ),
            dtype=np.float32,
        )

    def _parking_box_local_bounds(self) -> tuple[float, float, float, float]:
        if self._scenario is None:
            raise RuntimeError("Cannot evaluate parking without a scenario")
        return self._scenario.lane.gap_local_bounds(
            gap_center_s=self._scenario.gap_center_s,
            gap_length_m=self._scenario.gap_length,
            margin_m=self.config.parking_margin_m,
        )

    def _ego_local_vertices(
        self,
        transform: carla.Transform | None = None,
    ) -> tuple[tuple[float, float], ...]:
        if self._scenario is None:
            raise RuntimeError("Cannot project ego vertices without a scenario")
        lane = self._scenario.lane
        vertices = self._ego.bounding_box.get_world_vertices(
            transform or self._ego.get_transform()
        )
        return tuple(lane.to_local_xy(vertex.x, vertex.y) for vertex in vertices)

    def _footprint_inside_gap(self) -> bool:
        s_min, s_max, l_min, l_max = self._parking_box_local_bounds()
        return all(
            s_min <= s <= s_max and l_min <= l <= l_max
            for s, l in self._ego_local_vertices()
        )

    def _parking_condition(self) -> bool:
        if self._scenario is None:
            raise RuntimeError("Cannot evaluate parking without a scenario")
        footprint_inside = self._footprint_inside_gap()
        yaw_error = abs(
            self._wrapped_degrees(
                self._ego.get_transform().rotation.yaw
                - self._scenario.lane.yaw_degrees
            )
        )
        return (
            footprint_inside
            and yaw_error <= self.config.success_angle_degrees
            and self._speed_mps() <= self.config.success_speed_mps
        )

    def _goal_pose_error(self) -> tuple[float, float]:
        if self._scenario is None:
            raise RuntimeError("Cannot evaluate goal pose without a scenario")
        s_min, s_max, l_min, l_max = self._parking_box_local_bounds()
        transform = self._ego.get_transform()
        distance = box_overshoot_distance(
            points_xy=self._ego_local_vertices(transform),
            x_min=s_min,
            x_max=s_max,
            y_min=l_min,
            y_max=l_max,
        )
        yaw_error = abs(
            self._wrapped_degrees(
                transform.rotation.yaw - self._scenario.lane.yaw_degrees
            )
        )
        return distance, yaw_error

    def _potential(self) -> float:
        distance, yaw_error = self._goal_pose_error()
        return parking_potential(
            distance_m=distance,
            yaw_error_degrees=yaw_error,
            config=self.config,
        )

    def _speed_mps(self) -> float:
        velocity = self._ego.get_velocity()
        return math.hypot(velocity.x, velocity.y)

    def _stop_and_place_ego(
        self,
        transform: carla.Transform | None = None,
    ) -> None:
        self._ego.apply_control(self._adapter.emergency_stop().as_carla())
        # Reset-only state clearing; policy actions never impose a target velocity.
        self._ego.set_target_velocity(carla.Vector3D())
        self._ego.set_target_angular_velocity(carla.Vector3D())
        self._ego.set_transform(transform or self._initial_transform)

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

    @classmethod
    def _lane_transform(
        cls,
        world: carla.World,
        lane: ParkingLane,
        s: float,
        *,
        lateral_jitter_m: float = 0.0,
        yaw_jitter_degrees: float = 0.0,
    ) -> carla.Transform:
        query_x, query_y = lane.to_world_xy(s, lane.approach_lateral_offset_m)
        waypoint = world.get_map().get_waypoint(
            carla.Location(query_x, query_y, lane.origin_z),
            lane_type=carla.LaneType.Driving,
        )
        if waypoint is None:
            raise RuntimeError(
                f"No driving lane for {lane.name!r} at s={s:.2f} "
                f"(x={query_x:.2f}, y={query_y:.2f})"
            )
        location = waypoint.transform.location
        rx, ry = lane.right_xy()
        spawn_x = location.x + lateral_jitter_m * rx
        spawn_y = location.y + lateral_jitter_m * ry
        wp_yaw = waypoint.transform.rotation.yaw
        base_yaw = (
            wp_yaw
            if abs(cls._wrapped_degrees(wp_yaw - lane.yaw_degrees)) <= 45.0
            else lane.yaw_degrees
        )
        rotation = carla.Rotation(
            pitch=waypoint.transform.rotation.pitch,
            yaw=base_yaw + yaw_jitter_degrees,
            roll=waypoint.transform.rotation.roll,
        )
        return carla.Transform(
            carla.Location(spawn_x, spawn_y, location.z + 0.3),
            rotation,
        )

    @classmethod
    def _spawn_ego(
        cls,
        world: carla.World,
        lane: ParkingLane = DEFAULT_TOWN05_LANE,
    ) -> tuple[carla.Vehicle, carla.Transform]:
        blueprint = world.get_blueprint_library().find("vehicle.tesla.model3")
        blueprint.set_attribute("role_name", "hero")
        transform = cls._lane_transform(world, lane, lane.approach_start_s)
        actor = world.try_spawn_actor(blueprint, transform)
        if actor is None:
            raise RuntimeError(
                f"Could not spawn ego on lane {lane.name!r} at s={lane.approach_start_s:.2f}"
            )
        if not isinstance(actor, carla.Vehicle):
            actor.destroy()
            raise TypeError("Ego blueprint did not spawn a vehicle")
        return actor, transform
