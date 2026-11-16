import carla, time

def main() -> None:
    # Setup
    client = carla.Client()
    world = client.get_world()

    # World settings
    settings = world.get_settings()
    settings.synchronous_mode = True
    world.apply_settings(settings)

    # Main loop
    while True:
        time.sleep(0.15)
        world.tick()
    