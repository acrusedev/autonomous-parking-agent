import carla

class Map:
    """
    Wrapper over CARLA's map class.
    This class is responsible for generating environment for training.
    This class clears and fills the scene with necessary content before each Epoch.
    """
    # CARLA allows to generate map only with content we requrie
    LAYERS_TO_BE_INCLUDED_IN_GENERATION_PROCESS = carla.MapLayer(
        carla.MapLayer.Ground
        | carla.MapLayer.Foliage
        | carla.MapLayer.StreetLights
        # | carla.MapLayer.Buildings
        # | carla.MapLayer.Decals
        # | carla.MapLayer.Props
        # | carla.MapLayer.Particles
        # | carla.MapLayer.Walls
        # carla.MapLayer.ParkedVehicles
    )

    def __init__(self):
        pass

    @property
    def map_name(self) -> str:
        return "Town05_Opt"


