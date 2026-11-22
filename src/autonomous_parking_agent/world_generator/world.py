import carla
from carla import Client
from .map import Map

class World:
    """
    Wrapper around CARLA's World object that prepares
    the world for simulation purposes
    """
    def __init__(self, client: Client) -> None:
        self.__client = client
        self.__map = Map()
        self.load_world()
        self.__apply_settings(init=True)

    def load_world(self):
        """
        Loads CARLA's world
        """
        client_version = self.__client.get_client_version()
        server_version = self.__client.get_server_version()
        if client_version != server_version:
            raise RuntimeError(
                f"CARLA client {client_version} does not match server {server_version}"
            )
        self.__world = self.__client.load_world(
            self.__map.map_name,
            True,
            self.__map.LAYERS_TO_BE_INCLUDED_IN_GENERATION_PROCESS
        )

    def __apply_settings(self, init=True):
        """Apply or restore CARLA world timing settings.

        Prepare a fixed 0.05 s world step and physics substeps for the scene.
        Scene generation runs asynchronously before the caller takes over ticking.
        """
        settings = self.__world.get_settings()

        if init:
            # Keep the world advancing while spawning and placing the scene.
            settings.synchronous_mode = False

            # World ticks every 0.05s
            settings.fixed_delta_seconds = 0.05
            # Max duration of one world update inside of one world tick
            settings.max_substep_delta_time = 0.01
            # Max number of world updates inside of one world tick
            settings.max_substeps = 10
        else:
            settings.synchronous_mode = False

        self.__world.apply_settings(settings)

    def as_world(self) -> carla.World:
        """
        Return World object as carla.World
        """
        return self.__world

    def tick(self) -> int:
        return self.__world.tick()

    def enable_synchronous_mode(self) -> None:
        settings = self.__world.get_settings()
        settings.synchronous_mode = True
        self.__world.apply_settings(settings)

    def close(self):
        self.__apply_settings(init=False)
