import argparse
from contextlib import ExitStack, closing
import math

import carla

from autonomous_parking_agent.control import (
    DirectionAdapter,
    ExecutedControl,
    InvalidActionError,
)
from autonomous_parking_agent.lidar import EgoLidar
from autonomous_parking_agent.parking_sensors import ParkingSensors
from autonomous_parking_agent.world_generator import World, Generator


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--debug-rays", action="store_true", help="Draw the parking sensor rays")
    parser.add_argument("--debug-lidar", action="store_true", help="Print LiDAR frame diagnostics")
    parser.add_argument(
        "--debug-control",
        action="store_true",
        help="Print requested actions and controls executed by the adapter",
    )
    parser.add_argument(
        "--signed-throttle",
        type=float,
        default=0.0,
        help="Diagnostic signed throttle in [-1, 1]",
    )
    parser.add_argument(
        "--brake",
        type=float,
        default=0.0,
        help="Diagnostic brake in [0, 1]",
    )
    parser.add_argument(
        "--steer",
        type=float,
        default=0.0,
        help="Diagnostic steering in [-1, 1]",
    )
    preview_options = parser.add_mutually_exclusive_group()
    preview_options.add_argument("--rgb-preview", action="store_true", help="Show LiDAR over the RGB camera")
    preview_options.add_argument("--no-preview", action="store_true", help="Run without a preview window")
    args = parser.parse_args()
    requested_action = (args.signed_throttle, args.brake, args.steer)

    # Setup
    client = carla.Client()
    # timeout after generating the world takes more that 2mins.
    client.set_timeout(120.0)

    world = World(client=client)
    try:
        carla_world = world.as_world()
        ego = _spawn_ego(carla_world)
        adapter = DirectionAdapter()

        try:
            generator = Generator(carla_world, seed=42)
            try:
                generator.generate_scenario(ego)
                sensors = ParkingSensors(ego)
                world.enable_synchronous_mode()
                with ExitStack() as resources:
                    lidar = resources.enter_context(closing(EgoLidar(ego)))
                    preview = None
                    if args.rgb_preview:
                        from autonomous_parking_agent.lidar_preview import LidarPreview

                        preview = resources.enter_context(closing(LidarPreview(ego)))
                    elif not args.no_preview:
                        from autonomous_parking_agent.lidar_cloud_preview import LidarCloudPreview

                        preview = resources.enter_context(closing(LidarCloudPreview(ego)))
                    while True:
                        executed = None
                        speed = 0.0
                        for _ in range(2):
                            executed, speed = _apply_action(
                                ego,
                                adapter,
                                requested_action,
                            )
                            frame = world.tick()
                        scan = lidar.read(frame)
                        snapshot = carla_world.get_snapshot()
                        if snapshot.frame != frame:
                            raise RuntimeError(
                                f"CARLA advanced to frame {snapshot.frame} while reading frame {frame}"
                            )
                        sensors.read(snapshot, draw_debug=args.debug_rays)
                        if preview is not None and not preview.update(scan):
                            break
                        if args.debug_lidar:
                            print(
                                f"world={snapshot.frame} lidar={scan.frame} "
                                f"time={snapshot.timestamp.elapsed_seconds:.3f}s "
                                f"lidar_time={scan.timestamp:.3f}s points={len(scan)}",
                                flush=True,
                            )
                        if args.debug_control:
                            print(
                                f"action={requested_action} "
                                f"executed=({executed.throttle:.3f}, "
                                f"{executed.brake:.3f}, {executed.steer:.3f}) "
                                f"reverse={executed.reverse} "
                                f"phase={adapter.snapshot.phase.value} "
                                f"speed={speed:.3f}m/s",
                                flush=True,
                            )
            finally:
                generator.close()
        finally:
            if ego.is_alive:
                ego.apply_control(adapter.emergency_stop().as_carla())
            ego.destroy()
    except KeyboardInterrupt:
        pass
    finally:
        world.close()


def _spawn_ego(world: carla.World) -> carla.Vehicle:
    blueprint = world.get_blueprint_library().find("vehicle.tesla.model3")
    blueprint.set_attribute("role_name", "hero")
    waypoint = world.get_map().get_waypoint(
        carla.Location(190.0, -102.0, 0.0), lane_type=carla.LaneType.Driving
    )
    if waypoint is None:
        raise RuntimeError("No driving lane at the ego start position")

    transform = waypoint.transform
    location = transform.location
    spawn = carla.Transform(
        carla.Location(location.x, location.y, location.z + 0.3), transform.rotation
    )
    ego = world.try_spawn_actor(blueprint, spawn)
    if ego is None:
        raise RuntimeError("Could not spawn ego at the parking approach")
    return ego


def _apply_action(
    ego: carla.Vehicle,
    adapter: DirectionAdapter,
    action: tuple[float, float, float],
) -> tuple[ExecutedControl, float]:
    """Apply one adapter update using the latest measured vehicle speed."""
    velocity = ego.get_velocity()
    speed = math.sqrt(velocity.x**2 + velocity.y**2 + velocity.z**2)
    try:
        executed = adapter.step(action, speed_mps=speed)
    except InvalidActionError:
        ego.apply_control(adapter.emergency_stop().as_carla())
        raise
    ego.apply_control(executed.as_carla())
    return executed, speed
