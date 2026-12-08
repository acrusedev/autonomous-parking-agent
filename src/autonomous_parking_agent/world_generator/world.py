import carla
from carla import Client
from .map import Map


class World:
    """
    Wrapper around CARLA's World object that prepares
    the world for simulation purposes
    """

    def __init__(
        self,
        client: Client,
        *,
        no_rendering_mode: bool = False,
    ) -> None:
        self.__client = client
        self.__no_rendering_mode = no_rendering_mode
        self.__map = Map()
        self.load_world()
        self.__original_settings = self.__world.get_settings()
        self.__apply_settings()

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
            self.__map.LAYERS_TO_BE_INCLUDED_IN_GENERATION_PROCESS,
        )

    def __apply_settings(self):
        """Apply CARLA world timing settings.

        Prepare a fixed 0.05 s world step and physics substeps for the scene.
        Scene generation runs asynchronously before the caller takes over ticking.
        """
        settings = self.__world.get_settings()
        # Keep the world advancing while spawning and placing the scene.
        settings.synchronous_mode = False
        settings.no_rendering_mode = self.__no_rendering_mode
        # World ticks every 0.05s.
        settings.fixed_delta_seconds = 0.05
        settings.max_substep_delta_time = 0.01
        settings.max_substeps = 10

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
        settings.no_rendering_mode = self.__no_rendering_mode
        self.__world.apply_settings(settings)

    def close(self):
        self.__world.apply_settings(self.__original_settings)
