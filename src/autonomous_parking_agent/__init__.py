import carla, time

from autonomous_parking_agent.world_generator import World

def main() -> None:
    # Setup
    client = carla.Client()

    world = World(client=client)

    # Main loop
    while True:
        try:
            world.tick()
        except KeyboardInterrupt:
            world.close()
            break