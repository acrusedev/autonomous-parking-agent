import carla

def parking_bounding_box() -> tuple[carla.Location, carla.Location]:
    """
    Returns the bounding box of the parking area.
    parking start: Location(x=187.0, y=-94.0, z=0)
    parking end: Location(x=184.0, y=92.0, z=0)
    """

    return (carla.Location(187.0, -94.0, 0),
            carla.Location(184.0, 92.0, 0))


class Map:
    """
    Wrapper over CARLA's map class.
    This class is responsible for generating environment for training.
    This class clears and fills the scene with necessary content before each Epoch.
    """
    # CARLA allows to generate map only with content we require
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