import argparse

import carla

from autonomous_parking_agent.parking_sensors import ParkingSensors
from autonomous_parking_agent.world_generator import World, Generator


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--debug-rays", action="store_true", help="Draw the parking sensor rays")
    args = parser.parse_args()

    # Setup
    client = carla.Client()
    # timeout after generating the world takes more that 2mins.
    client.set_timeout(120.0)

    world = World(client=client)
    try:
        carla_world = world.as_world()
        ego = _spawn_ego(carla_world)
        try:
            generator = Generator(carla_world, seed=42)
            try:
                generator.generate_scenario(ego)
                sensors = ParkingSensors(ego)
                world.enable_synchronous_mode()
                while True:
                    world.tick()
                    world.tick()
                    sensors.read(carla_world.get_snapshot(), draw_debug=args.debug_rays)
            finally:
                generator.close()
        finally:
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
