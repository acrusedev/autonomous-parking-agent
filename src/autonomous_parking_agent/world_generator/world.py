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

        When ``init`` is True, enable synchronous mode with a fixed 0.05 s
        world step and physics substeps. When False, disable synchronous mode
        so later scripts are not left waiting on ``world.tick()``.
        """
        settings = self.__world.get_settings()

        if init:
            # Set synchronous mode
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

    def close(self):
        self.__apply_settings(init=False)
