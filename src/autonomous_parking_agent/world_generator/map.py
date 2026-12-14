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
    # CARLA allows to generate map only with content we require.
    BASE_LAYERS = carla.MapLayer(
        carla.MapLayer.Ground
        | carla.MapLayer.Foliage
        | carla.MapLayer.StreetLights
    )
    # Optional street-side structure groups toggled independently at episode
    # reset for richer background domain randomization (8 combinations).
    # ParkedVehicles stays excluded because Generator owns all obstacle vehicles.
    WALLS_LAYER = carla.MapLayer(carla.MapLayer.Walls)
    BUILDINGS_LAYER = carla.MapLayer(carla.MapLayer.Buildings)
    PROPS_LAYER = carla.MapLayer(
        carla.MapLayer.Props
        | carla.MapLayer.Decals
        | carla.MapLayer.Particles
    )
    BACKGROUND_STRUCTURE_LAYERS = carla.MapLayer(
        WALLS_LAYER | BUILDINGS_LAYER | PROPS_LAYER
    )
    LAYERS_TO_BE_INCLUDED_IN_GENERATION_PROCESS = BASE_LAYERS

    def __init__(self, map_name: str = "Town05_Opt"):
        self._map_name = map_name

    @property
    def map_name(self) -> str:
        return self._map_name

    @property
    def supports_map_layers(self) -> bool:
        return self._map_name.endswith("_Opt")