# Generated from CARLA 0.9.16; incomplete argument and property types.
from _typeshed import Incomplete
from typing import Any, ClassVar, overload

class AckermannControllerSettings:
    __instance_size__: ClassVar[int] = ...
    accel_kd: Incomplete
    accel_ki: Incomplete
    accel_kp: Incomplete
    speed_kd: Incomplete
    speed_ki: Incomplete
    speed_kp: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)speed_kp=0.0 [, (float)speed_ki=0.0 [, (float)speed_kd=0.0 [, (float)accel_kp=0.0 [, (float)accel_ki=0.0 [, (float)accel_kd=0.0]]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (AckermannControllerSettings)arg1, (AckermannControllerSettings)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (AckermannControllerSettings)arg1, (AckermannControllerSettings)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class Actor:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def add_angular_impulse(self, *args, **kwargs) -> None:
        """add_angular_impulse( (Actor)arg1, (Vector3D)angular_impulse) -> None :"""

    def add_force(self, *args, **kwargs) -> None:
        """add_force( (Actor)arg1, (Vector3D)force) -> None :"""

    def add_impulse(self, *args, **kwargs) -> None:
        """add_impulse( (Actor)arg1, (Vector3D)impulse) -> None :"""

    def add_torque(self, *args, **kwargs) -> None:
        """add_torque( (Actor)arg1, (Vector3D)torque) -> None :"""

    def destroy(self, *args, **kwargs) -> bool:
        """destroy( (Actor)arg1) -> bool :"""

    def disable_constant_velocity(self, *args, **kwargs) -> None:
        """disable_constant_velocity( (Actor)arg1) -> None :"""

    def enable_constant_velocity(self, *args, **kwargs) -> None:
        """enable_constant_velocity( (Actor)arg1, (Vector3D)velocity) -> None :"""

    def get_acceleration(self, *args, **kwargs) -> Vector3D:
        """get_acceleration( (Actor)arg1) -> Vector3D :"""

    def get_angular_velocity(self, *args, **kwargs) -> Vector3D:
        """get_angular_velocity( (Actor)arg1) -> Vector3D :"""

    def get_bone_names(self, *args, **kwargs) -> list[Any]:
        """get_bone_names( (Actor)arg1) -> list :"""

    def get_bone_relative_transforms(self, *args, **kwargs) -> list[Any]:
        """get_bone_relative_transforms( (Actor)arg1) -> list :"""

    def get_bone_world_transforms(self, *args, **kwargs) -> list[Any]:
        """get_bone_world_transforms( (Actor)arg1) -> list :"""

    def get_component_names(self, *args, **kwargs) -> list[Any]:
        """get_component_names( (Actor)arg1) -> list :"""

    def get_component_relative_transform(self, *args, **kwargs) -> Transform:
        """get_component_relative_transform( (Actor)arg1, (str)component_name) -> Transform :"""

    def get_component_world_transform(self, *args, **kwargs) -> Transform:
        """get_component_world_transform( (Actor)arg1, (str)component_name) -> Transform :"""

    def get_location(self, *args, **kwargs) -> Location:
        """get_location( (Actor)arg1) -> Location :"""

    def get_socket_names(self, *args, **kwargs) -> list[Any]:
        """get_socket_names( (Actor)arg1) -> list :"""

    def get_socket_relative_transforms(self, *args, **kwargs) -> list[Any]:
        """get_socket_relative_transforms( (Actor)arg1) -> list :"""

    def get_socket_world_transforms(self, *args, **kwargs) -> list[Any]:
        """get_socket_world_transforms( (Actor)arg1) -> list :"""

    def get_transform(self, *args, **kwargs) -> Transform:
        """get_transform( (Actor)arg1) -> Transform :"""

    def get_velocity(self, *args, **kwargs) -> Vector3D:
        """get_velocity( (Actor)arg1) -> Vector3D :"""

    def get_world(self, *args, **kwargs) -> World:
        """get_world( (Actor)arg1) -> World :"""

    def set_collisions(self, *args, **kwargs) -> None:
        """set_collisions( (Actor)arg1 [, (bool)enabled=True]) -> None :"""

    def set_enable_gravity(self, *args, **kwargs) -> None:
        """set_enable_gravity( (Actor)arg1 [, (bool)enabled=True]) -> None :"""

    def set_location(self, *args, **kwargs) -> None:
        """set_location( (Actor)arg1, (Location)location) -> None :"""

    def set_simulate_physics(self, *args, **kwargs) -> None:
        """set_simulate_physics( (Actor)arg1 [, (bool)enabled=True]) -> None :"""

    def set_target_angular_velocity(self, *args, **kwargs) -> None:
        """set_target_angular_velocity( (Actor)arg1, (Vector3D)angular_velocity) -> None :"""

    def set_target_velocity(self, *args, **kwargs) -> None:
        """set_target_velocity( (Actor)arg1, (Vector3D)velocity) -> None :"""

    def set_transform(self, *args, **kwargs) -> None:
        """set_transform( (Actor)arg1, (Transform)transform) -> None :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def actor_state(self) -> Any:
        ...

    @property
    def attributes(self) -> Any:
        ...

    @property
    def bounding_box(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

    @property
    def is_active(self) -> Any:
        ...

    @property
    def is_alive(self) -> Any:
        ...

    @property
    def is_dormant(self) -> Any:
        ...

    @property
    def parent(self) -> Any:
        ...

    @property
    def semantic_tags(self) -> Any:
        ...

    @property
    def type_id(self) -> Any:
        ...

class ActorAttribute:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def as_bool(self, *args, **kwargs) -> bool:
        """as_bool( (ActorAttribute)arg1) -> bool :"""

    def as_color(self, *args, **kwargs) -> Color:
        """as_color( (ActorAttribute)arg1) -> Color :"""

    def as_float(self, *args, **kwargs) -> float:
        """as_float( (ActorAttribute)arg1) -> float :"""

    def as_int(self, *args, **kwargs) -> int:
        """as_int( (ActorAttribute)arg1) -> int :"""

    def as_str(self, *args, **kwargs) -> str:
        """as_str( (ActorAttribute)arg1) -> str :"""

    def __bool__(self) -> bool:
        """__bool__( (ActorAttribute)arg1) -> bool :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (ActorAttribute)arg1, (bool)arg2) -> bool :
__eq__( (ActorAttribute)arg1, (GBufferTextureID)arg2) -> bool :
__eq__( (ActorAttribute)arg1, (float)arg2) -> bool :
__eq__( (ActorAttribute)arg1, (str)arg2) -> bool :
__eq__( (ActorAttribute)arg1, (Color)arg2) -> bool :
__eq__( (ActorAttribute)arg1, (ActorAttribute)arg2) -> bool :"""

    def __float__(self) -> float:
        """__float__( (ActorAttribute)arg1) -> float :"""

    def __int__(self) -> int:
        """__int__( (ActorAttribute)arg1) -> int :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (ActorAttribute)arg1, (bool)arg2) -> bool :
__ne__( (ActorAttribute)arg1, (GBufferTextureID)arg2) -> bool :
__ne__( (ActorAttribute)arg1, (float)arg2) -> bool :
__ne__( (ActorAttribute)arg1, (str)arg2) -> bool :
__ne__( (ActorAttribute)arg1, (Color)arg2) -> bool :
__ne__( (ActorAttribute)arg1, (ActorAttribute)arg2) -> bool :"""

    def __nonzero__(self, *args, **kwargs) -> bool:
        """__nonzero__( (ActorAttribute)arg1) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

    @property
    def is_modifiable(self) -> Any:
        ...

    @property
    def recommended_values(self) -> Any:
        ...

    @property
    def type(self) -> Any:
        ...

class ActorAttributeType:
    Bool: ClassVar[ActorAttributeType] = ...
    Float: ClassVar[ActorAttributeType] = ...
    Int: ClassVar[ActorAttributeType] = ...
    RGBColor: ClassVar[ActorAttributeType] = ...
    String: ClassVar[ActorAttributeType] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class ActorBlueprint:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_attribute(self, *args, **kwargs) -> ActorAttribute:
        """get_attribute( (ActorBlueprint)arg1, (str)arg2) -> ActorAttribute :"""

    def has_attribute(self, *args, **kwargs) -> bool:
        """has_attribute( (ActorBlueprint)arg1, (str)arg2) -> bool :"""

    def has_tag(self, *args, **kwargs) -> bool:
        """has_tag( (ActorBlueprint)arg1, (str)arg2) -> bool :"""

    def match_tags(self, *args, **kwargs) -> bool:
        """match_tags( (ActorBlueprint)arg1, (str)arg2) -> bool :"""

    def set_attribute(self, *args, **kwargs) -> None:
        """set_attribute( (ActorBlueprint)arg1, (str)arg2, (str)arg3) -> None :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (ActorBlueprint)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

    @property
    def tags(self) -> Any:
        ...

class ActorList:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def filter(self, *args, **kwargs) -> ActorList:
        """filter( (ActorList)arg1, (str)wildcard_pattern) -> ActorList :"""

    def find(self, *args, **kwargs) -> Actor:
        """find( (ActorList)arg1, (int)id) -> Actor :"""

    def __getitem__(self, index) -> Actor:
        """__getitem__( (ActorList)arg1, (int)arg2) -> Actor :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (ActorList)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

class ActorSnapshot:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_acceleration(self, *args, **kwargs) -> Vector3D:
        """get_acceleration( (ActorSnapshot)arg1) -> Vector3D :"""

    def get_angular_velocity(self, *args, **kwargs) -> Vector3D:
        """get_angular_velocity( (ActorSnapshot)arg1) -> Vector3D :"""

    def get_transform(self, *args, **kwargs) -> Transform:
        """get_transform( (ActorSnapshot)arg1) -> Transform :"""

    def get_velocity(self, *args, **kwargs) -> Vector3D:
        """get_velocity( (ActorSnapshot)arg1) -> Vector3D :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

class ActorState:
    Active: ClassVar[ActorState] = ...
    Dormant: ClassVar[ActorState] = ...
    Invalid: ClassVar[ActorState] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class AttachmentType:
    Rigid: ClassVar[AttachmentType] = ...
    SpringArm: ClassVar[AttachmentType] = ...
    SpringArmGhost: ClassVar[AttachmentType] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class BlueprintLibrary:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def filter(self, *args, **kwargs) -> BlueprintLibrary:
        """filter( (BlueprintLibrary)arg1, (str)wildcard_pattern) -> BlueprintLibrary :"""

    def filter_by_attribute(self, *args, **kwargs) -> BlueprintLibrary:
        """filter_by_attribute( (BlueprintLibrary)arg1, (str)name, (str)value) -> BlueprintLibrary :"""

    def find(self, *args, **kwargs) -> ActorBlueprint:
        """find( (BlueprintLibrary)arg1, (str)id) -> ActorBlueprint :"""

    def __getitem__(self, index) -> ActorBlueprint:
        """__getitem__( (BlueprintLibrary)arg1, (int)arg2) -> ActorBlueprint :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (BlueprintLibrary)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

class BoundingBox:
    __instance_size__: ClassVar[int] = ...
    extent: Incomplete
    location: Incomplete
    rotation: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__([  (object)location=<carla.libcarla.Location object at 0x0000015F8F128580> [, (Location)extent=<carla.libcarla.Vector3D object at 0x0000015F8F128510> [, (Vector3D)rotation=<carla.libcarla.Rotation object at 0x0000015F8F1285F0>]]]) -> None :"""

    def contains(self, *args, **kwargs) -> bool:
        """contains( (BoundingBox)arg1, (Location)arg2, (Transform)point) -> bool :"""

    def get_local_vertices(self, *args, **kwargs) -> list[Any]:
        """get_local_vertices( (BoundingBox)arg1) -> list :"""

    def get_world_vertices(self, *args, **kwargs) -> list[Any]:
        """get_world_vertices( (BoundingBox)arg1, (Transform)bbox_transform) -> list :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (BoundingBox)arg1, (BoundingBox)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (BoundingBox)arg1, (BoundingBox)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def actor_id(self) -> Any:
        ...

class CAMEvent(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_message_count(self, *args, **kwargs) -> int:
        """get_message_count( (CAMEvent)arg1) -> int :"""

    def __getitem__(self, index) -> CAMMessage:
        """__getitem__( (CAMEvent)arg1, (int)arg2) -> CAMMessage :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (CAMEvent)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

class CAMMessage:
    __instance_size__: ClassVar[int] = ...
    power: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def get(self, *args, **kwargs) -> dict[Any, Any]:
        """get( (CAMMessage)arg1) -> dict :"""

    def __reduce__(self) -> Any:
        ...

class CityObjectLabel:
    Any: ClassVar[CityObjectLabel] = ...
    Bicycle: ClassVar[CityObjectLabel] = ...
    Bridge: ClassVar[CityObjectLabel] = ...
    Buildings: ClassVar[CityObjectLabel] = ...
    Bus: ClassVar[CityObjectLabel] = ...
    Car: ClassVar[CityObjectLabel] = ...
    Dynamic: ClassVar[CityObjectLabel] = ...
    Fences: ClassVar[CityObjectLabel] = ...
    Ground: ClassVar[CityObjectLabel] = ...
    GuardRail: ClassVar[CityObjectLabel] = ...
    Motorcycle: ClassVar[CityObjectLabel] = ...
    NONE: ClassVar[CityObjectLabel] = ...
    Other: ClassVar[CityObjectLabel] = ...
    Pedestrians: ClassVar[CityObjectLabel] = ...
    Poles: ClassVar[CityObjectLabel] = ...
    RailTrack: ClassVar[CityObjectLabel] = ...
    Rider: ClassVar[CityObjectLabel] = ...
    RoadLines: ClassVar[CityObjectLabel] = ...
    Roads: ClassVar[CityObjectLabel] = ...
    Sidewalks: ClassVar[CityObjectLabel] = ...
    Sky: ClassVar[CityObjectLabel] = ...
    Static: ClassVar[CityObjectLabel] = ...
    Terrain: ClassVar[CityObjectLabel] = ...
    TrafficLight: ClassVar[CityObjectLabel] = ...
    TrafficSigns: ClassVar[CityObjectLabel] = ...
    Train: ClassVar[CityObjectLabel] = ...
    Truck: ClassVar[CityObjectLabel] = ...
    Vegetation: ClassVar[CityObjectLabel] = ...
    Walls: ClassVar[CityObjectLabel] = ...
    Water: ClassVar[CityObjectLabel] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class Client:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1 [, (str)host='127.0.0.1' [, (int)port=2000 [, (int)worker_threads=0]]]) -> None :"""

    def apply_batch(self, *args, **kwargs) -> None:
        """apply_batch( (Client)arg1, (object)commands [, (bool)do_tick=False]) -> None :"""

    def apply_batch_sync(self, *args, **kwargs) -> list[Any]:
        """apply_batch_sync( (Client)arg1, (object)commands [, (bool)do_tick=False]) -> list :"""

    def generate_opendrive_world(self, *args, **kwargs) -> World:
        """generate_opendrive_world( (Client)arg1, (str)opendrive [, (OpendriveGenerationParameters)parameters=<carla.libcarla.OpendriveGenerationParameters object at 0x0000015F8F136290> [, (bool)reset_settings=True]]) -> World :"""

    def get_available_maps(self, *args, **kwargs) -> list[Any]:
        """get_available_maps( (Client)arg1) -> list :"""

    def get_client_version(self, *args, **kwargs) -> str:
        """get_client_version( (Client)arg1) -> str :"""

    def get_required_files(self, *args, **kwargs) -> list[Any]:
        """get_required_files( (Client)arg1 [, (str)folder='' [, (bool)download=True]]) -> list :"""

    def get_server_version(self, *args, **kwargs) -> str:
        """get_server_version( (Client)arg1) -> str :"""

    def get_trafficmanager(self, *args, **kwargs) -> TrafficManager:
        """get_trafficmanager( (Client)arg1 [, (int)port=8000]) -> TrafficManager :"""

    def get_world(self, *args, **kwargs) -> World:
        """get_world( (Client)arg1) -> World :"""

    def load_world(self, map_name: str, reset_settings: bool = True, map_layers=MapLayer.All) -> World:
        """load_world( (Client)arg1, (str)map_name [, (bool)reset_settings=True [, (MapLayer)map_layers=carla.libcarla.MapLayer.All]]) -> World :"""

    def load_world_if_different(self, *args, **kwargs) -> None:
        """load_world_if_different( (Client)arg1, (str)map_name [, (bool)reset_settings=True [, (MapLayer)map_layers=carla.libcarla.MapLayer.All]]) -> None :"""

    def reload_world(self, *args, **kwargs) -> World:
        """reload_world( (Client)arg1 [, (bool)reset_settings=True]) -> World :"""

    def replay_file(self, *args, **kwargs) -> str:
        """replay_file( (Client)arg1, (str)name, (float)time_start, (float)duration, (int)follow_id [, (bool)replay_sensors=False [, (Transform)offset=<carla.libcarla.Transform object at 0x0000015F8F0C20C0>]]) -> str :"""

    def request_file(self, *args, **kwargs) -> None:
        """request_file( (Client)arg1, (str)name) -> None :"""

    def set_files_base_folder(self, *args, **kwargs) -> bool:
        """set_files_base_folder( (Client)arg1, (str)path) -> bool :"""

    def set_replayer_ignore_hero(self, *args, **kwargs) -> None:
        """set_replayer_ignore_hero( (Client)arg1, (bool)ignore_hero) -> None :"""

    def set_replayer_ignore_spectator(self, *args, **kwargs) -> None:
        """set_replayer_ignore_spectator( (Client)arg1, (bool)ignore_spectator) -> None :"""

    def set_replayer_time_factor(self, *args, **kwargs) -> None:
        """set_replayer_time_factor( (Client)arg1, (float)time_factor) -> None :"""

    def set_timeout(self, *args, **kwargs) -> None:
        """set_timeout( (Client)arg1, (float)seconds) -> None :"""

    def show_recorder_actors_blocked(self, *args, **kwargs) -> str:
        """show_recorder_actors_blocked( (Client)arg1, (str)name, (float)min_time, (float)min_distance) -> str :"""

    def show_recorder_collisions(self, *args, **kwargs) -> str:
        """show_recorder_collisions( (Client)arg1, (str)name, (str)type1, (str)type2) -> str :"""

    def show_recorder_file_info(self, *args, **kwargs) -> str:
        """show_recorder_file_info( (Client)arg1, (str)name, (bool)show_all) -> str :"""

    def start_recorder(self, *args, **kwargs) -> str:
        """start_recorder( (Client)arg1, (str)name [, (bool)additional_data=False]) -> str :"""

    def stop_recorder(self, *args, **kwargs) -> None:
        """stop_recorder( (Client)arg1) -> None :"""

    def stop_replayer(self, *args, **kwargs) -> None:
        """stop_replayer( (Client)arg1, (bool)keep_actors) -> None :"""

    def __reduce__(self) -> Any:
        ...

class ClientSideSensor(Sensor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

class CollisionEvent(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def actor(self) -> Any:
        ...

    @property
    def normal_impulse(self) -> Any:
        ...

    @property
    def other_actor(self) -> Any:
        ...

class Color:
    __instance_size__: ClassVar[int] = ...
    a: Incomplete
    b: Incomplete
    g: Incomplete
    r: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (int)r=0 [, (int)g=0 [, (int)b=0 [, (int)a=255]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Color)arg1, (Color)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Color)arg1, (Color)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class ColorConverter:
    CityScapesPalette: ClassVar[ColorConverter] = ...
    Depth: ClassVar[ColorConverter] = ...
    LogarithmicDepth: ClassVar[ColorConverter] = ...
    Raw: ClassVar[ColorConverter] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class CustomV2XData:
    __instance_size__: ClassVar[int] = ...
    power: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def get(self, *args, **kwargs) -> dict[Any, Any]:
        """get( (CustomV2XData)arg1) -> dict :"""

    def __reduce__(self) -> Any:
        ...

class CustomV2XEvent(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_message_count(self, *args, **kwargs) -> int:
        """get_message_count( (CustomV2XEvent)arg1) -> int :"""

    def __getitem__(self, index) -> CustomV2XData:
        """__getitem__( (CustomV2XEvent)arg1, (int)arg2) -> CustomV2XData :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (CustomV2XEvent)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

class DVSEvent:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def pol(self) -> Any:
        ...

    @property
    def t(self) -> Any:
        ...

    @property
    def x(self) -> Any:
        ...

    @property
    def y(self) -> Any:
        ...

class DVSEventArray(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def to_array(self, *args, **kwargs) -> list[Any]:
        """to_array( (DVSEventArray)arg1) -> list :"""

    def to_array_pol(self, *args, **kwargs) -> list[Any]:
        """to_array_pol( (DVSEventArray)arg1) -> list :"""

    def to_array_t(self, *args, **kwargs) -> list[Any]:
        """to_array_t( (DVSEventArray)arg1) -> list :"""

    def to_array_x(self, *args, **kwargs) -> list[Any]:
        """to_array_x( (DVSEventArray)arg1) -> list :"""

    def to_array_y(self, *args, **kwargs) -> list[Any]:
        """to_array_y( (DVSEventArray)arg1) -> list :"""

    def to_image(self, *args, **kwargs) -> list[Any]:
        """to_image( (DVSEventArray)arg1) -> list :"""

    def __getitem__(self, index) -> DVSEvent:
        """__getitem__( (DVSEventArray)arg1, (int)arg2) -> DVSEvent :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (DVSEventArray)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (DVSEventArray)arg1, (int)arg2, (DVSEvent)arg3) -> None :"""

    @property
    def fov(self) -> Any:
        ...

    @property
    def height(self) -> Any:
        ...

    @property
    def raw_data(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

class DebugHelper:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def clear_debug_shape(self, *args, **kwargs) -> None:
        """clear_debug_shape( (DebugHelper)arg1) -> None :"""

    def clear_debug_string(self, *args, **kwargs) -> None:
        """clear_debug_string( (DebugHelper)arg1) -> None :"""

    def draw_arrow(self, *args, **kwargs) -> None:
        """draw_arrow( (DebugHelper)arg1, (Location)begin, (Location)end [, (float)thickness=0.10000000149011612 [, (float)arrow_size=0.10000000149011612 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F128900> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]]) -> None :"""

    def draw_box(self, *args, **kwargs) -> None:
        """draw_box( (DebugHelper)arg1, (BoundingBox)box, (Rotation)rotation [, (float)thickness=0.10000000149011612 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F128820> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_hud_arrow(self, *args, **kwargs) -> None:
        """draw_hud_arrow( (DebugHelper)arg1, (Location)begin, (Location)end [, (float)thickness=0.10000000149011612 [, (float)arrow_size=0.10000000149011612 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F128890> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]]) -> None :"""

    def draw_hud_box(self, *args, **kwargs) -> None:
        """draw_hud_box( (DebugHelper)arg1, (BoundingBox)box, (Rotation)rotation [, (float)thickness=0.10000000149011612 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F1287B0> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_hud_line(self, *args, **kwargs) -> None:
        """draw_hud_line( (DebugHelper)arg1, (Location)begin, (Location)end [, (float)thickness=0.10000000149011612 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F128970> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_hud_point(self, *args, **kwargs) -> None:
        """draw_hud_point( (DebugHelper)arg1, (Location)location [, (float)size=0.10000000149011612 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F128A50> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_line(self, *args, **kwargs) -> None:
        """draw_line( (DebugHelper)arg1, (Location)begin, (Location)end [, (float)thickness=0.10000000149011612 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F1289E0> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_point(self, *args, **kwargs) -> None:
        """draw_point( (DebugHelper)arg1, (Location)location [, (float)size=0.10000000149011612 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F128AC0> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_string(self, *args, **kwargs) -> None:
        """draw_string( (DebugHelper)arg1, (Location)location, (str)text [, (bool)draw_shadow=False [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F128740> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def __reduce__(self) -> Any:
        ...

class EnvironmentObject:
    bounding_box: Incomplete
    id: Incomplete
    name: Incomplete
    transform: Incomplete
    type: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

class FakeImage:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def append(self, *args, **kwargs) -> None:
        """append( (object)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (object)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (object)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (object)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (object)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (object)arg1, (object)arg2, (object)arg3) -> None :"""

    @property
    def fov(self) -> Any:
        ...

    @property
    def height(self) -> Any:
        ...

    @property
    def raw_data(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

class FloatColor:
    __instance_size__: ClassVar[int] = ...
    a: Incomplete
    b: Incomplete
    g: Incomplete
    r: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)r=0 [, (float)g=0.0 [, (float)b=0.0 [, (float)a=1.0]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (FloatColor)arg1, (FloatColor)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (FloatColor)arg1, (FloatColor)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class GBufferTextureID:
    CustomDepth: ClassVar[GBufferTextureID] = ...
    CustomStencil: ClassVar[GBufferTextureID] = ...
    GBufferA: ClassVar[GBufferTextureID] = ...
    GBufferB: ClassVar[GBufferTextureID] = ...
    GBufferC: ClassVar[GBufferTextureID] = ...
    GBufferD: ClassVar[GBufferTextureID] = ...
    GBufferE: ClassVar[GBufferTextureID] = ...
    GBufferF: ClassVar[GBufferTextureID] = ...
    SSAO: ClassVar[GBufferTextureID] = ...
    SceneColor: ClassVar[GBufferTextureID] = ...
    SceneDepth: ClassVar[GBufferTextureID] = ...
    SceneStencil: ClassVar[GBufferTextureID] = ...
    Velocity: ClassVar[GBufferTextureID] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class GearPhysicsControl:
    __instance_size__: ClassVar[int] = ...
    down_ratio: Incomplete
    ratio: Incomplete
    up_ratio: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)ratio=1.0 [, (float)down_ratio=0.5 [, (float)up_ratio=0.6499999761581421]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (GearPhysicsControl)arg1, (GearPhysicsControl)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (GearPhysicsControl)arg1, (GearPhysicsControl)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class GeoLocation:
    __instance_size__: ClassVar[int] = ...
    altitude: Incomplete
    latitude: Incomplete
    longitude: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)latitude=0.0 [, (float)longitude=0.0 [, (float)altitude=0.0]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (GeoLocation)arg1, (GeoLocation)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (GeoLocation)arg1, (GeoLocation)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class GnssMeasurement(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def altitude(self) -> Any:
        ...

    @property
    def latitude(self) -> Any:
        ...

    @property
    def longitude(self) -> Any:
        ...

class IMUMeasurement(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def accelerometer(self) -> Any:
        ...

    @property
    def compass(self) -> Any:
        ...

    @property
    def gyroscope(self) -> Any:
        ...

class Image(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def convert(self, *args, **kwargs) -> None:
        """convert( (Image)arg1, (ColorConverter)color_converter) -> None :"""

    def save_to_disk(self, *args, **kwargs) -> str:
        """save_to_disk( (Image)arg1, (str)path [, (ColorConverter)color_converter=carla.libcarla.ColorConverter.Raw]) -> str :"""

    def __getitem__(self, index) -> Color:
        """__getitem__( (Image)arg1, (int)arg2) -> Color :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (Image)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (Image)arg1, (int)arg2, (Color)arg3) -> None :"""

    @property
    def fov(self) -> Any:
        ...

    @property
    def height(self) -> Any:
        ...

    @property
    def raw_data(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

class Junction:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_waypoints( (Junction)arg1, (LaneType)arg2) -> list :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def bounding_box(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

class LabelledPoint:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def label(self) -> Any:
        ...

    @property
    def location(self) -> Any:
        ...

class Landmark:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_lane_validities(self, *args, **kwargs) -> list[Any]:
        """get_lane_validities( (Landmark)arg1) -> list :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def country(self) -> Any:
        ...

    @property
    def distance(self) -> Any:
        ...

    @property
    def h_offset(self) -> Any:
        ...

    @property
    def height(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

    @property
    def is_dynamic(self) -> Any:
        ...

    @property
    def name(self) -> Any:
        ...

    @property
    def orientation(self) -> Any:
        ...

    @property
    def pitch(self) -> Any:
        ...

    @property
    def road_id(self) -> Any:
        ...

    @property
    def roll(self) -> Any:
        ...

    @property
    def s(self) -> Any:
        ...

    @property
    def sub_type(self) -> Any:
        ...

    @property
    def t(self) -> Any:
        ...

    @property
    def text(self) -> Any:
        ...

    @property
    def transform(self) -> Any:
        ...

    @property
    def type(self) -> Any:
        ...

    @property
    def unit(self) -> Any:
        ...

    @property
    def value(self) -> Any:
        ...

    @property
    def waypoint(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

    @property
    def z_offset(self) -> Any:
        ...

class LandmarkOrientation:
    Both: ClassVar[LandmarkOrientation] = ...
    Negative: ClassVar[LandmarkOrientation] = ...
    Positive: ClassVar[LandmarkOrientation] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class LandmarkType:
    AbsoluteNoStop: ClassVar[str] = ...
    AccessForbidden: ClassVar[str] = ...
    AccessForbiddenBicycle: ClassVar[str] = ...
    AccessForbiddenHeight: ClassVar[str] = ...
    AccessForbiddenMotorvehicles: ClassVar[str] = ...
    AccessForbiddenTrucks: ClassVar[str] = ...
    AccessForbiddenWeight: ClassVar[str] = ...
    AccessForbiddenWidth: ClassVar[str] = ...
    AccessForbiddenWrongDirection: ClassVar[str] = ...
    CautionBicycle: ClassVar[str] = ...
    CautionPedestrian: ClassVar[str] = ...
    CityBegin: ClassVar[str] = ...
    CityEnd: ClassVar[str] = ...
    Danger: ClassVar[str] = ...
    DeadEnd: ClassVar[str] = ...
    ForbiddenOvertakingMotorvehicles: ClassVar[str] = ...
    ForbiddenOvertakingTrucks: ClassVar[str] = ...
    ForbiddenUTurn: ClassVar[str] = ...
    HasWayNextIntersection: ClassVar[str] = ...
    Highway: ClassVar[str] = ...
    LanesMerging: ClassVar[str] = ...
    LevelCrossing: ClassVar[str] = ...
    MandatoryLeftRightDirection: ClassVar[str] = ...
    MandatoryTurnDirection: ClassVar[str] = ...
    MaximumSpeed: ClassVar[str] = ...
    PassRightLeft: ClassVar[str] = ...
    PriorityWay: ClassVar[str] = ...
    PriorityWayEnd: ClassVar[str] = ...
    RecomendedSpeed: ClassVar[str] = ...
    RecomendedSpeedEnd: ClassVar[str] = ...
    RestrictedStop: ClassVar[str] = ...
    Roundabout: ClassVar[str] = ...
    StopSign: ClassVar[str] = ...
    TwoChoiceTurnDirection: ClassVar[str] = ...
    YieldSign: ClassVar[str] = ...

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

class LaneChange:
    Both: ClassVar[LaneChange] = ...
    Left: ClassVar[LaneChange] = ...
    NONE: ClassVar[LaneChange] = ...
    Right: ClassVar[LaneChange] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class LaneInvasionEvent(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def actor(self) -> Any:
        ...

    @property
    def crossed_lane_markings(self) -> Any:
        ...

class LaneInvasionSensor(ClientSideSensor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

class LaneMarking:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def color(self) -> Any:
        ...

    @property
    def lane_change(self) -> Any:
        ...

    @property
    def type(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

class LaneMarkingColor:
    Blue: ClassVar[LaneMarkingColor] = ...
    Green: ClassVar[LaneMarkingColor] = ...
    Other: ClassVar[LaneMarkingColor] = ...
    Red: ClassVar[LaneMarkingColor] = ...
    Standard: ClassVar[LaneMarkingColor] = ...
    White: ClassVar[LaneMarkingColor] = ...
    Yellow: ClassVar[LaneMarkingColor] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class LaneMarkingType:
    BottsDots: ClassVar[LaneMarkingType] = ...
    Broken: ClassVar[LaneMarkingType] = ...
    BrokenBroken: ClassVar[LaneMarkingType] = ...
    BrokenSolid: ClassVar[LaneMarkingType] = ...
    Curb: ClassVar[LaneMarkingType] = ...
    Grass: ClassVar[LaneMarkingType] = ...
    NONE: ClassVar[LaneMarkingType] = ...
    Other: ClassVar[LaneMarkingType] = ...
    Solid: ClassVar[LaneMarkingType] = ...
    SolidBroken: ClassVar[LaneMarkingType] = ...
    SolidSolid: ClassVar[LaneMarkingType] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class LaneType:
    Any: ClassVar[LaneType] = ...
    Bidirectional: ClassVar[LaneType] = ...
    Biking: ClassVar[LaneType] = ...
    Border: ClassVar[LaneType] = ...
    Driving: ClassVar[LaneType] = ...
    Entry: ClassVar[LaneType] = ...
    Exit: ClassVar[LaneType] = ...
    Median: ClassVar[LaneType] = ...
    NONE: ClassVar[LaneType] = ...
    OffRamp: ClassVar[LaneType] = ...
    OnRamp: ClassVar[LaneType] = ...
    Parking: ClassVar[LaneType] = ...
    Rail: ClassVar[LaneType] = ...
    Restricted: ClassVar[LaneType] = ...
    RoadWorks: ClassVar[LaneType] = ...
    Shoulder: ClassVar[LaneType] = ...
    Sidewalk: ClassVar[LaneType] = ...
    Special1: ClassVar[LaneType] = ...
    Special2: ClassVar[LaneType] = ...
    Special3: ClassVar[LaneType] = ...
    Stop: ClassVar[LaneType] = ...
    Tram: ClassVar[LaneType] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class LidarDetection:
    __instance_size__: ClassVar[int] = ...
    intensity: Incomplete
    point: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class LidarMeasurement(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_point_count(self, *args, **kwargs) -> int:
        """get_point_count( (LidarMeasurement)arg1, (int)channel) -> int :"""

    def save_to_disk(self, *args, **kwargs) -> str:
        """save_to_disk( (LidarMeasurement)arg1, (str)path) -> str :"""

    def __getitem__(self, index) -> LidarDetection:
        """__getitem__( (LidarMeasurement)arg1, (int)arg2) -> LidarDetection :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (LidarMeasurement)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (LidarMeasurement)arg1, (int)arg2, (LidarDetection)arg3) -> None :"""

    @property
    def channels(self) -> Any:
        ...

    @property
    def horizontal_angle(self) -> Any:
        ...

    @property
    def raw_data(self) -> Any:
        ...

class Light:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def set_color(self, *args, **kwargs) -> None:
        """set_color( (Light)arg1, (Color)color) -> None :"""

    def set_intensity(self, *args, **kwargs) -> None:
        """set_intensity( (Light)arg1, (float)intensity) -> None :"""

    def set_light_group(self, *args, **kwargs) -> None:
        """set_light_group( (Light)arg1, (LightGroup)light_group) -> None :"""

    def set_light_state(self, *args, **kwargs) -> None:
        """set_light_state( (Light)arg1, (LightState)light_state) -> None :"""

    def turn_off(self, *args, **kwargs) -> None:
        """turn_off( (Light)arg1) -> None :"""

    def turn_on(self, *args, **kwargs) -> None:
        """turn_on( (Light)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def color(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

    @property
    def intensity(self) -> Any:
        ...

    @property
    def is_on(self) -> Any:
        ...

    @property
    def light_group(self) -> Any:
        ...

    @property
    def light_state(self) -> Any:
        ...

    @property
    def location(self) -> Any:
        ...

class LightGroup:
    Building: ClassVar[LightGroup] = ...
    NONE: ClassVar[LightGroup] = ...
    Other: ClassVar[LightGroup] = ...
    Street: ClassVar[LightGroup] = ...
    Vehicle: ClassVar[LightGroup] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class LightManager:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_all_lights(self, *args, **kwargs) -> list[Any]:
        """get_all_lights( (LightManager)arg1 [, (LightGroup)light_group=carla.libcarla.LightGroup.NONE]) -> list :"""

    def get_color(self, *args, **kwargs) -> list[Any]:
        """get_color( (LightManager)arg1, (object)lights) -> list :"""

    def get_intensity(self, *args, **kwargs) -> list[Any]:
        """get_intensity( (LightManager)arg1, (object)lights) -> list :"""

    def get_light_group(self, *args, **kwargs) -> list[Any]:
        """get_light_group( (LightManager)arg1, (object)lights) -> list :"""

    def get_light_state(self, *args, **kwargs) -> list[Any]:
        """get_light_state( (LightManager)arg1, (object)lights) -> list :"""

    def get_turned_off_lights(self, *args, **kwargs) -> list[Any]:
        """get_turned_off_lights( (LightManager)arg1 [, (LightGroup)light_group=carla.libcarla.LightGroup.NONE]) -> list :"""

    def get_turned_on_lights(self, *args, **kwargs) -> list[Any]:
        """get_turned_on_lights( (LightManager)arg1 [, (LightGroup)light_group=carla.libcarla.LightGroup.NONE]) -> list :"""

    def is_active(self, *args, **kwargs) -> list[Any]:
        """is_active( (LightManager)arg1, (object)lights) -> list :"""

    def set_active(self, *args, **kwargs) -> None:
        """set_active( (LightManager)arg1, (object)lights, (object)active) -> None :"""

    def set_color(self, *args, **kwargs) -> None:
        """set_color( (LightManager)arg1, (object)lights, (Color)color) -> None :"""

    def set_colors(self, *args, **kwargs) -> None:
        """set_colors( (LightManager)arg1, (object)lights, (object)colors) -> None :"""

    def set_day_night_cycle(self, *args, **kwargs) -> None:
        """set_day_night_cycle( (LightManager)arg1, (bool)active) -> None :"""

    def set_intensities(self, *args, **kwargs) -> None:
        """set_intensities( (LightManager)arg1, (object)lights, (object)intensities) -> None :"""

    def set_intensity(self, *args, **kwargs) -> None:
        """set_intensity( (LightManager)arg1, (object)lights, (float)intensity) -> None :"""

    def set_light_group(self, *args, **kwargs) -> None:
        """set_light_group( (LightManager)arg1, (object)lights, (LightGroup)light_group) -> None :"""

    def set_light_groups(self, *args, **kwargs) -> None:
        """set_light_groups( (LightManager)arg1, (object)lights, (object)light_groups) -> None :"""

    def set_light_state(self, *args, **kwargs) -> None:
        """set_light_state( (LightManager)arg1, (object)lights, (LightState)light_state) -> None :"""

    def set_light_states(self, *args, **kwargs) -> None:
        """set_light_states( (LightManager)arg1, (object)lights, (object)light_states) -> None :"""

    def turn_off(self, *args, **kwargs) -> None:
        """turn_off( (LightManager)arg1, (object)lights) -> None :"""

    def turn_on(self, *args, **kwargs) -> None:
        """turn_on( (LightManager)arg1, (object)lights) -> None :"""

    def __reduce__(self) -> Any:
        ...

class LightState:
    __instance_size__: ClassVar[int] = ...
    active: Incomplete
    color: Incomplete
    group: Incomplete
    intensity: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)intensity=0.0 [, (Color)color=<carla.libcarla.Color object at 0x0000015F8F128C80> [, (LightGroup)group=carla.libcarla.LightGroup.NONE [, (bool)active=False]]]]) -> None :"""

    def __reduce__(self) -> Any:
        ...

class Location(Vector3D):
    __instance_size__: ClassVar[int] = ...
    x: Incomplete
    y: Incomplete
    z: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0.0 [, (float)y=0.0 [, (float)z=0.0]]]) -> None :
__init__( (object)arg1, (Vector3D)rhs) -> None :"""

    def distance(self, *args, **kwargs) -> float:
        """distance( (Location)arg1, (Location)location) -> float :"""

    def __abs__(self) -> Vector3D:
        """__abs__( (Location)arg1) -> Vector3D :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Location)arg1, (Location)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Location)arg1, (Location)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class Map:

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1, (str)name, (str)xodr_content) -> None :"""

    def cook_in_memory_map(self, *args, **kwargs) -> None:
        """cook_in_memory_map( (Map)arg1 [, (str)path='']) -> None :"""

    def generate_waypoints(self, *args, **kwargs) -> list[Any]:
        """generate_waypoints( (Map)arg1, (float)distance) -> list :"""

    def geolocation_to_transform(self, *args, **kwargs) -> Location:
        """geolocation_to_transform( (Map)arg1, (GeoLocation)geo_location) -> Location :"""

    def get_all_landmarks(self, *args, **kwargs) -> list[Any]:
        """get_all_landmarks( (Map)arg1) -> list :"""

    def get_all_landmarks_from_id(self, *args, **kwargs) -> list[Any]:
        """get_all_landmarks_from_id( (Map)arg1, (str)opendrive_id) -> list :"""

    def get_all_landmarks_of_type(self, *args, **kwargs) -> list[Any]:
        """get_all_landmarks_of_type( (Map)arg1, (str)type) -> list :"""

    def get_all_road_marks(self, *args, **kwargs) -> list[Any]:
        """get_all_road_marks( (Map)arg1) -> list :"""

    def get_all_road_marks_of_type(self, *args, **kwargs) -> list[Any]:
        """get_all_road_marks_of_type( (Map)arg1, (str)type) -> list :"""

    def get_crosswalks(self, *args, **kwargs) -> list[Any]:
        """get_crosswalks( (Map)arg1) -> list :"""

    def get_landmark_group(self, *args, **kwargs) -> list[Any]:
        """get_landmark_group( (Map)arg1, (Landmark)landmark) -> list :"""

    def get_road_marks_from_id(self, *args, **kwargs) -> list[Any]:
        """get_road_marks_from_id( (Map)arg1, (str)opendrive_id) -> list :"""

    def get_spawn_points(self, *args, **kwargs) -> list[Any]:
        """get_spawn_points( (Map)arg1) -> list :"""

    def get_topology(self, *args, **kwargs) -> list[Any]:
        """get_topology( (Map)arg1) -> list :"""

    def get_waypoint(self, *args, **kwargs) -> Waypoint:
        """get_waypoint( (Map)arg1, (Location)location [, (bool)project_to_road=True [, (GBufferTextureID)lane_type=carla.libcarla.LaneType.Driving]]) -> Waypoint :"""

    def get_waypoint_xodr(self, *args, **kwargs) -> Waypoint:
        """get_waypoint_xodr( (Map)arg1, (int)road_id, (GBufferTextureID)lane_id, (float)s) -> Waypoint :"""

    def save_to_disk(self, *args, **kwargs) -> None:
        """save_to_disk( (Map)arg1 [, (str)path='']) -> None :"""

    def to_opendrive(self, *args, **kwargs) -> str:
        """to_opendrive( (Map)arg1) -> str :"""

    def transform_to_geolocation(self, *args, **kwargs) -> GeoLocation:
        """transform_to_geolocation( (Map)arg1, (Location)location) -> GeoLocation :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def name(self) -> Any:
        ...

class MapLayer:
    All: ClassVar[MapLayer] = ...
    Buildings: ClassVar[MapLayer] = ...
    Decals: ClassVar[MapLayer] = ...
    Foliage: ClassVar[MapLayer] = ...
    Ground: ClassVar[MapLayer] = ...
    NONE: ClassVar[MapLayer] = ...
    ParkedVehicles: ClassVar[MapLayer] = ...
    Particles: ClassVar[MapLayer] = ...
    Props: ClassVar[MapLayer] = ...
    StreetLights: ClassVar[MapLayer] = ...
    Walls: ClassVar[MapLayer] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class MaterialParameter:
    AO_Roughness_Metallic_Emissive: ClassVar[MaterialParameter] = ...
    Diffuse: ClassVar[MaterialParameter] = ...
    Emissive: ClassVar[MaterialParameter] = ...
    Normal: ClassVar[MaterialParameter] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class ObstacleDetectionEvent(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def actor(self) -> Any:
        ...

    @property
    def distance(self) -> Any:
        ...

    @property
    def other_actor(self) -> Any:
        ...

class OpendriveGenerationParameters:
    __instance_size__: ClassVar[int] = ...
    additional_width: Incomplete
    enable_mesh_visibility: Incomplete
    enable_pedestrian_navigation: Incomplete
    max_road_length: Incomplete
    smooth_junctions: Incomplete
    vertex_distance: Incomplete
    wall_height: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1 [, (float)vertex_distance=2.0 [, (float)max_road_length=50.0 [, (float)wall_height=1.0 [, (float)additional_width=0.6 [, (bool)smooth_junctions=True [, (bool)enable_mesh_visibility=True [, (bool)enable_pedestrian_navigation=True]]]]]]]) -> None :"""

    def __reduce__(self) -> Any:
        ...

class OpticalFlowImage(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_color_coded_flow(self, *args, **kwargs) -> FakeImage:
        """get_color_coded_flow( (OpticalFlowImage)arg1) -> FakeImage :"""

    def __getitem__(self, index) -> OpticalFlowPixel:
        """__getitem__( (OpticalFlowImage)arg1, (int)arg2) -> OpticalFlowPixel :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (OpticalFlowImage)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (OpticalFlowImage)arg1, (int)arg2, (OpticalFlowPixel)arg3) -> None :"""

    @property
    def fov(self) -> Any:
        ...

    @property
    def height(self) -> Any:
        ...

    @property
    def raw_data(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

class OpticalFlowPixel:
    __instance_size__: ClassVar[int] = ...
    x: Incomplete
    y: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0 [, (float)y=0]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (OpticalFlowPixel)arg1, (OpticalFlowPixel)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (OpticalFlowPixel)arg1, (OpticalFlowPixel)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class Osm2Odr:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    @staticmethod
    def convert(*args, **kwargs) -> str:
        """convert( (str)osm_file [, (Osm2OdrSettings)settings=<carla.libcarla.Osm2OdrSettings object at 0x0000015F8D1FFD30>]) -> str :"""

    def __reduce__(self) -> Any:
        ...

class Osm2OdrSettings:
    __instance_size__: ClassVar[int] = ...
    all_junctions_with_traffic_lights: Incomplete
    center_map: Incomplete
    default_lane_width: Incomplete
    elevation_layer_height: Incomplete
    generate_traffic_lights: Incomplete
    offset_x: Incomplete
    offset_y: Incomplete
    proj_string: Incomplete
    use_offsets: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def set_osm_way_types(self, *args, **kwargs) -> None:
        """set_osm_way_types( (Osm2OdrSettings)arg1, (list)way_types) -> None :"""

    def set_traffic_light_excluded_way_types(self, *args, **kwargs) -> None:
        """set_traffic_light_excluded_way_types( (Osm2OdrSettings)arg1, (list)way_types) -> None :"""

    def __reduce__(self) -> Any:
        ...

class RadarDetection:
    __instance_size__: ClassVar[int] = ...
    altitude: Incomplete
    azimuth: Incomplete
    depth: Incomplete
    velocity: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class RadarMeasurement(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_detection_count(self, *args, **kwargs) -> int:
        """get_detection_count( (RadarMeasurement)arg1) -> int :"""

    def __getitem__(self, index) -> RadarDetection:
        """__getitem__( (RadarMeasurement)arg1, (int)arg2) -> RadarDetection :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (RadarMeasurement)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (RadarMeasurement)arg1, (int)arg2, (RadarDetection)arg3) -> None :"""

    @property
    def raw_data(self) -> Any:
        ...

class RoadMark:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def distance(self) -> Any:
        ...

    @property
    def heading(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

    @property
    def length(self) -> Any:
        ...

    @property
    def name(self) -> Any:
        ...

    @property
    def orientation(self) -> Any:
        ...

    @property
    def pitch(self) -> Any:
        ...

    @property
    def road_id(self) -> Any:
        ...

    @property
    def roll(self) -> Any:
        ...

    @property
    def s(self) -> Any:
        ...

    @property
    def t(self) -> Any:
        ...

    @property
    def transform(self) -> Any:
        ...

    @property
    def type(self) -> Any:
        ...

    @property
    def waypoint(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

    @property
    def z_offset(self) -> Any:
        ...

class RoadMarkOrientation:
    Both: ClassVar[RoadMarkOrientation] = ...
    Negative: ClassVar[RoadMarkOrientation] = ...
    Positive: ClassVar[RoadMarkOrientation] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class Rotation:
    __instance_size__: ClassVar[int] = ...
    pitch: Incomplete
    roll: Incomplete
    yaw: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)pitch=0.0 [, (float)yaw=0.0 [, (float)roll=0.0]]]) -> None :"""

    def get_forward_vector(self, *args, **kwargs) -> Vector3D:
        """get_forward_vector( (Rotation)arg1) -> Vector3D :"""

    def get_right_vector(self, *args, **kwargs) -> Vector3D:
        """get_right_vector( (Rotation)arg1) -> Vector3D :"""

    def get_up_vector(self, *args, **kwargs) -> Vector3D:
        """get_up_vector( (Rotation)arg1) -> Vector3D :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Rotation)arg1, (Rotation)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Rotation)arg1, (Rotation)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class SemanticLidarDetection:
    __instance_size__: ClassVar[int] = ...
    cos_inc_angle: Incomplete
    object_idx: Incomplete
    object_tag: Incomplete
    point: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class SemanticLidarMeasurement(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_point_count(self, *args, **kwargs) -> int:
        """get_point_count( (SemanticLidarMeasurement)arg1, (int)channel) -> int :"""

    def save_to_disk(self, *args, **kwargs) -> str:
        """save_to_disk( (SemanticLidarMeasurement)arg1, (str)path) -> str :"""

    def __getitem__(self, index) -> SemanticLidarDetection:
        """__getitem__( (SemanticLidarMeasurement)arg1, (int)arg2) -> SemanticLidarDetection :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (SemanticLidarMeasurement)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (SemanticLidarMeasurement)arg1, (int)arg2, (SemanticLidarDetection)arg3) -> None :"""

    @property
    def channels(self) -> Any:
        ...

    @property
    def horizontal_angle(self) -> Any:
        ...

    @property
    def raw_data(self) -> Any:
        ...

class Sensor(Actor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def is_listening(self, *args, **kwargs) -> bool:
        """is_listening( (Sensor)arg1) -> bool :"""

    def listen(self, *args, **kwargs) -> None:
        """listen( (Sensor)arg1, (object)callback) -> None :"""

    def stop(self, *args, **kwargs) -> None:
        """stop( (Sensor)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class SensorData:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def frame(self) -> Any:
        ...

    @property
    def frame_number(self) -> Any:
        ...

    @property
    def timestamp(self) -> Any:
        ...

    @property
    def transform(self) -> Any:
        ...

class ServerSideSensor(Sensor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def disable_for_ros(self, *args, **kwargs) -> None:
        """disable_for_ros( (ServerSideSensor)arg1) -> None :"""

    def enable_for_ros(self, *args, **kwargs) -> None:
        """enable_for_ros( (ServerSideSensor)arg1) -> None :"""

    def enable_gbuffers(self, *args, **kwargs) -> None:
        """enable_gbuffers( (ServerSideSensor)arg1, (bool)enable) -> None :"""

    def get_ignored_vehicles(self, *args, **kwargs) -> object:
        """get_ignored_vehicles( (ServerSideSensor)arg1) -> object :"""

    def is_enabled_for_ros(self, *args, **kwargs) -> bool:
        """is_enabled_for_ros( (ServerSideSensor)arg1) -> bool :"""

    def is_listening_gbuffer(self, *args, **kwargs) -> bool:
        """is_listening_gbuffer( (ServerSideSensor)arg1, (int)gbuffer_id) -> bool :"""

    def listen_to_gbuffer(self, *args, **kwargs) -> None:
        """listen_to_gbuffer( (ServerSideSensor)arg1, (int)gbuffer_id, (object)callback) -> None :"""

    def send(self, *args, **kwargs) -> None:
        """send( (ServerSideSensor)arg1, (str)message) -> None :"""

    def set_ignored_vehicles(self, *args, **kwargs) -> None:
        """set_ignored_vehicles( (ServerSideSensor)arg1, (list)vehicle_ids) -> None :"""

    def stop_gbuffer(self, *args, **kwargs) -> None:
        """stop_gbuffer( (ServerSideSensor)arg1, (int)gbuffer_id) -> None :"""

    def __reduce__(self) -> Any:
        ...

class TextureColor:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1, (int)arg2, (int)arg3) -> None :"""

    def get(self, *args, **kwargs) -> Color:
        """get( (TextureColor)arg1, (GBufferTextureID)arg2, (GBufferTextureID)arg3) -> Color :"""

    def set(self, *args, **kwargs) -> None:
        """set( (TextureColor)arg1, (GBufferTextureID)arg2, (GBufferTextureID)arg3, (Color)arg4) -> None :"""

    def set_dimensions(self, *args, **kwargs) -> None:
        """set_dimensions( (TextureColor)arg1, (int)arg2, (int)arg3) -> None :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def height(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

class TextureFloatColor:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1, (int)arg2, (int)arg3) -> None :"""

    def get(self, *args, **kwargs) -> FloatColor:
        """get( (TextureFloatColor)arg1, (GBufferTextureID)arg2, (GBufferTextureID)arg3) -> FloatColor :"""

    def set(self, *args, **kwargs) -> None:
        """set( (TextureFloatColor)arg1, (GBufferTextureID)arg2, (GBufferTextureID)arg3, (FloatColor)arg4) -> None :"""

    def set_dimensions(self, *args, **kwargs) -> None:
        """set_dimensions( (TextureFloatColor)arg1, (int)arg2, (int)arg3) -> None :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def height(self) -> Any:
        ...

    @property
    def width(self) -> Any:
        ...

class Timestamp:
    __instance_size__: ClassVar[int] = ...
    delta_seconds: Incomplete
    elapsed_seconds: Incomplete
    frame: Incomplete
    frame_count: Incomplete
    platform_timestamp: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (int)frame=0 [, (float)elapsed_seconds=0.0 [, (float)delta_seconds=0.0 [, (float)platform_timestamp=0.0]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Timestamp)arg1, (Timestamp)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Timestamp)arg1, (Timestamp)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class TrafficLight(TrafficSign):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def freeze(self, *args, **kwargs) -> None:
        """freeze( (TrafficLight)arg1, (bool)freeze) -> None :"""

    def get_affected_lane_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_affected_lane_waypoints( (TrafficLight)arg1) -> list :"""

    def get_elapsed_time(self, *args, **kwargs) -> float:
        """get_elapsed_time( (TrafficLight)arg1) -> float :"""

    def get_green_time(self, *args, **kwargs) -> float:
        """get_green_time( (TrafficLight)arg1) -> float :"""

    def get_group_traffic_lights(self, *args, **kwargs) -> list[Any]:
        """get_group_traffic_lights( (TrafficLight)arg1) -> list :"""

    def get_light_boxes(self, *args, **kwargs) -> list[Any]:
        """get_light_boxes( (TrafficLight)arg1) -> list :"""

    def get_opendrive_id(self, *args, **kwargs) -> str:
        """get_opendrive_id( (TrafficLight)arg1) -> str :"""

    def get_pole_index(self, *args, **kwargs) -> int:
        """get_pole_index( (TrafficLight)arg1) -> int :"""

    def get_red_time(self, *args, **kwargs) -> float:
        """get_red_time( (TrafficLight)arg1) -> float :"""

    def get_state(self, *args, **kwargs) -> TrafficLightState:
        """get_state( (TrafficLight)arg1) -> TrafficLightState :"""

    def get_stop_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_stop_waypoints( (TrafficLight)arg1) -> list :"""

    def get_yellow_time(self, *args, **kwargs) -> float:
        """get_yellow_time( (TrafficLight)arg1) -> float :"""

    def is_frozen(self, *args, **kwargs) -> bool:
        """is_frozen( (TrafficLight)arg1) -> bool :"""

    def reset_group(self, *args, **kwargs) -> None:
        """reset_group( (TrafficLight)arg1) -> None :"""

    def set_green_time(self, *args, **kwargs) -> None:
        """set_green_time( (TrafficLight)arg1, (float)green_time) -> None :"""

    def set_red_time(self, *args, **kwargs) -> None:
        """set_red_time( (TrafficLight)arg1, (float)red_time) -> None :"""

    def set_state(self, *args, **kwargs) -> None:
        """set_state( (TrafficLight)arg1, (TrafficLightState)state) -> None :"""

    def set_yellow_time(self, *args, **kwargs) -> None:
        """set_yellow_time( (TrafficLight)arg1, (float)yellow_time) -> None :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def state(self) -> Any:
        ...

class TrafficLightState:
    Green: ClassVar[TrafficLightState] = ...
    Off: ClassVar[TrafficLightState] = ...
    Red: ClassVar[TrafficLightState] = ...
    Unknown: ClassVar[TrafficLightState] = ...
    Yellow: ClassVar[TrafficLightState] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class TrafficManager:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def auto_lane_change(self, *args, **kwargs) -> None:
        """auto_lane_change( (TrafficManager)arg1, (Actor)actor, (bool)enable) -> None :"""

    def collision_detection(self, *args, **kwargs) -> None:
        """collision_detection( (TrafficManager)arg1, (Actor)reference_actor, (Actor)other_actor, (bool)detect_collision) -> None :"""

    def distance_to_leading_vehicle(self, *args, **kwargs) -> None:
        """distance_to_leading_vehicle( (TrafficManager)arg1, (Actor)actor, (float)distance) -> None :"""

    def force_lane_change(self, *args, **kwargs) -> None:
        """force_lane_change( (TrafficManager)arg1, (Actor)actor, (bool)direction) -> None :"""

    def get_all_actions(self, *args, **kwargs) -> list[Any]:
        """get_all_actions( (TrafficManager)arg1, (Actor)actor) -> list :"""

    def get_next_action(self, *args, **kwargs) -> list[Any]:
        """get_next_action( (TrafficManager)arg1, (Actor)actor) -> list :"""

    def get_port(self, *args, **kwargs) -> int:
        """get_port( (TrafficManager)arg1) -> int :"""

    def global_lane_offset(self, *args, **kwargs) -> None:
        """global_lane_offset( (TrafficManager)arg1, (float)offset) -> None :"""

    def global_percentage_speed_difference(self, *args, **kwargs) -> None:
        """global_percentage_speed_difference( (TrafficManager)arg1, (float)percentage) -> None :"""

    def ignore_lights_percentage(self, *args, **kwargs) -> None:
        """ignore_lights_percentage( (TrafficManager)arg1, (Actor)actor, (float)perc) -> None :"""

    def ignore_signs_percentage(self, *args, **kwargs) -> None:
        """ignore_signs_percentage( (TrafficManager)arg1, (Actor)actor, (float)perc) -> None :"""

    def ignore_vehicles_percentage(self, *args, **kwargs) -> None:
        """ignore_vehicles_percentage( (TrafficManager)arg1, (Actor)actor, (float)perc) -> None :"""

    def ignore_walkers_percentage(self, *args, **kwargs) -> None:
        """ignore_walkers_percentage( (TrafficManager)arg1, (Actor)actor, (float)perc) -> None :"""

    def keep_slow_lane_rule_percentage(self, *args, **kwargs) -> None:
        """keep_slow_lane_rule_percentage( (TrafficManager)arg1, (Actor)actor, (float)perc) -> None :"""

    def random_left_lanechange_percentage(self, *args, **kwargs) -> None:
        """random_left_lanechange_percentage( (TrafficManager)arg1, (Actor)actor, (float)percentage) -> None :"""

    def random_right_lanechange_percentage(self, *args, **kwargs) -> None:
        """random_right_lanechange_percentage( (TrafficManager)arg1, (Actor)actor, (float)percentage) -> None :"""

    def set_boundaries_respawn_dormant_vehicles(self, *args, **kwargs) -> None:
        """set_boundaries_respawn_dormant_vehicles( (TrafficManager)arg1, (float)lower_bound, (float)upper_bound) -> None :"""

    def set_desired_speed(self, *args, **kwargs) -> None:
        """set_desired_speed( (TrafficManager)arg1, (Actor)actor, (float)speed) -> None :"""

    def set_global_distance_to_leading_vehicle(self, *args, **kwargs) -> None:
        """set_global_distance_to_leading_vehicle( (TrafficManager)arg1, (float)distance) -> None :"""

    def set_hybrid_physics_mode(self, *args, **kwargs) -> None:
        """set_hybrid_physics_mode( (TrafficManager)arg1, (bool)enabled) -> None :"""

    def set_hybrid_physics_radius(self, *args, **kwargs) -> None:
        """set_hybrid_physics_radius( (TrafficManager)arg1, (float)r) -> None :"""

    def set_osm_mode(self, *args, **kwargs) -> None:
        """set_osm_mode( (TrafficManager)arg1, (bool)mode_switch) -> None :"""

    def set_path(self, *args, **kwargs) -> None:
        """set_path( (TrafficManager)arg1, (Actor)actor, (list)path [, (bool)empty_buffer=True]) -> None :"""

    def set_random_device_seed(self, *args, **kwargs) -> None:
        """set_random_device_seed( (TrafficManager)arg1, (int)value) -> None :"""

    def set_respawn_dormant_vehicles(self, *args, **kwargs) -> None:
        """set_respawn_dormant_vehicles( (TrafficManager)arg1, (bool)mode_switch) -> None :"""

    def set_route(self, *args, **kwargs) -> None:
        """set_route( (TrafficManager)arg1, (Actor)actor, (list)path [, (bool)empty_buffer=True]) -> None :"""

    def set_synchronous_mode(self, *args, **kwargs) -> None:
        """set_synchronous_mode( (TrafficManager)arg1, (bool)mode_switch) -> None :"""

    def shut_down(self, *args, **kwargs) -> None:
        """shut_down( (TrafficManager)arg1) -> None :"""

    def update_vehicle_lights(self, *args, **kwargs) -> None:
        """update_vehicle_lights( (TrafficManager)arg1, (Actor)actor, (bool)do_update) -> None :"""

    def vehicle_lane_offset(self, *args, **kwargs) -> None:
        """vehicle_lane_offset( (TrafficManager)arg1, (Actor)actor, (float)offset) -> None :"""

    def vehicle_percentage_speed_difference(self, *args, **kwargs) -> None:
        """vehicle_percentage_speed_difference( (TrafficManager)arg1, (Actor)actor, (float)percentage) -> None :"""

    def __reduce__(self) -> Any:
        ...

class TrafficSign(Actor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def trigger_volume(self) -> Any:
        ...

class Transform:
    __instance_size__: ClassVar[int] = ...
    location: Incomplete
    rotation: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (Location)location=<carla.libcarla.Location object at 0x0000015F8F1284A0> [, (Rotation)rotation=<carla.libcarla.Rotation object at 0x0000015F8F1283C0>]]) -> None :"""

    def get_forward_vector(self, *args, **kwargs) -> Vector3D:
        """get_forward_vector( (Transform)arg1) -> Vector3D :"""

    def get_inverse_matrix(self, *args, **kwargs) -> list[Any]:
        """get_inverse_matrix( (Transform)arg1) -> list :"""

    def get_matrix(self, *args, **kwargs) -> list[Any]:
        """get_matrix( (Transform)arg1) -> list :"""

    def get_right_vector(self, *args, **kwargs) -> Vector3D:
        """get_right_vector( (Transform)arg1) -> Vector3D :"""

    def get_up_vector(self, *args, **kwargs) -> Vector3D:
        """get_up_vector( (Transform)arg1) -> Vector3D :"""

    def inverse_transform(self, *args, **kwargs) -> Vector3D:
        """inverse_transform( (Transform)arg1, (Vector3D)in_point) -> Vector3D :"""

    def transform(self, *args, **kwargs) -> Any:
        """transform( (Transform)arg1, (list)arg2) -> None :
transform( (Transform)arg1, (Vector3D)in_point) -> Vector3D :"""

    def transform_vector(self, *args, **kwargs) -> Vector3D:
        """transform_vector( (Transform)arg1, (Vector3D)in_point) -> Vector3D :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Transform)arg1, (Transform)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Transform)arg1, (Transform)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class Vector2D:
    __instance_size__: ClassVar[int] = ...
    x: Incomplete
    y: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0.0 [, (float)y=0.0]]) -> None :"""

    def length(self, *args, **kwargs) -> float:
        """length( (Vector2D)arg1) -> float :"""

    def make_unit_vector(self, *args, **kwargs) -> Vector2D:
        """make_unit_vector( (Vector2D)arg1) -> Vector2D :"""

    def squared_length(self, *args, **kwargs) -> float:
        """squared_length( (Vector2D)arg1) -> float :"""

    def __add__(self, other) -> object:
        """__add__( (Vector2D)arg1, (Vector2D)arg2) -> object :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Vector2D)arg1, (Vector2D)arg2) -> bool :"""

    def __iadd__(self, other) -> object:
        """__iadd__( (object)arg1, (Vector2D)arg2) -> object :"""

    def __idiv__(self, *args, **kwargs) -> object:
        """__idiv__( (object)arg1, (float)arg2) -> object :"""

    def __imul__(self, other) -> object:
        """__imul__( (object)arg1, (float)arg2) -> object :"""

    def __isub__(self, other) -> object:
        """__isub__( (object)arg1, (Vector2D)arg2) -> object :"""

    def __mul__(self, other) -> object:
        """__mul__( (Vector2D)arg1, (float)arg2) -> object :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Vector2D)arg1, (Vector2D)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    def __rmul__(self, other) -> object:
        """__rmul__( (Vector2D)arg1, (float)arg2) -> object :"""

    def __rtruediv__(self, other) -> object:
        """__rtruediv__( (Vector2D)arg1, (float)arg2) -> object :"""

    def __sub__(self, other) -> object:
        """__sub__( (Vector2D)arg1, (Vector2D)arg2) -> object :"""

    def __truediv__(self, other) -> object:
        """__truediv__( (Vector2D)arg1, (float)arg2) -> object :"""

class Vector3D:
    __instance_size__: ClassVar[int] = ...
    x: Incomplete
    y: Incomplete
    z: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0.0 [, (float)y=0.0 [, (float)z=0.0]]]) -> None :
__init__( (object)arg1, (Location)rhs) -> None :"""

    def cross(self, *args, **kwargs) -> Vector3D:
        """cross( (Vector3D)arg1, (Vector3D)vector) -> Vector3D :"""

    def distance(self, *args, **kwargs) -> float:
        """distance( (Vector3D)arg1, (Vector3D)vector) -> float :"""

    def distance_2d(self, *args, **kwargs) -> float:
        """distance_2d( (Vector3D)arg1, (Vector3D)vector) -> float :"""

    def distance_squared(self, *args, **kwargs) -> float:
        """distance_squared( (Vector3D)arg1, (Vector3D)vector) -> float :"""

    def distance_squared_2d(self, *args, **kwargs) -> float:
        """distance_squared_2d( (Vector3D)arg1, (Vector3D)vector) -> float :"""

    def dot(self, *args, **kwargs) -> float:
        """dot( (Vector3D)arg1, (Vector3D)vector) -> float :"""

    def dot_2d(self, *args, **kwargs) -> float:
        """dot_2d( (Vector3D)arg1, (Vector3D)vector) -> float :"""

    def get_vector_angle(self, *args, **kwargs) -> float:
        """get_vector_angle( (Vector3D)arg1, (Vector3D)vector) -> float :"""

    def length(self, *args, **kwargs) -> float:
        """length( (Vector3D)arg1) -> float :"""

    def make_unit_vector(self, *args, **kwargs) -> Vector3D:
        """make_unit_vector( (Vector3D)arg1) -> Vector3D :"""

    def squared_length(self, *args, **kwargs) -> float:
        """squared_length( (Vector3D)arg1) -> float :"""

    def __abs__(self) -> Vector3D:
        """__abs__( (Vector3D)arg1) -> Vector3D :"""

    def __add__(self, other) -> object:
        """__add__( (Vector3D)arg1, (Vector3D)arg2) -> object :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Vector3D)arg1, (Vector3D)arg2) -> bool :"""

    def __iadd__(self, other) -> object:
        """__iadd__( (object)arg1, (Vector3D)arg2) -> object :"""

    def __idiv__(self, *args, **kwargs) -> object:
        """__idiv__( (object)arg1, (float)arg2) -> object :"""

    def __imul__(self, other) -> object:
        """__imul__( (object)arg1, (float)arg2) -> object :"""

    def __isub__(self, other) -> object:
        """__isub__( (object)arg1, (Vector3D)arg2) -> object :"""

    def __mul__(self, other) -> object:
        """__mul__( (Vector3D)arg1, (float)arg2) -> object :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Vector3D)arg1, (Vector3D)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    def __rmul__(self, other) -> object:
        """__rmul__( (Vector3D)arg1, (float)arg2) -> object :"""

    def __rtruediv__(self, other) -> object:
        """__rtruediv__( (Vector3D)arg1, (float)arg2) -> object :"""

    def __sub__(self, other) -> object:
        """__sub__( (Vector3D)arg1, (Vector3D)arg2) -> object :"""

    def __truediv__(self, other) -> object:
        """__truediv__( (Vector3D)arg1, (float)arg2) -> object :"""

class Vehicle(Actor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def apply_ackermann_control(self, *args, **kwargs) -> None:
        """apply_ackermann_control( (Vehicle)arg1, (VehicleAckermannControl)control) -> None :"""

    def apply_ackermann_controller_settings(self, *args, **kwargs) -> None:
        """apply_ackermann_controller_settings( (Vehicle)arg1, (AckermannControllerSettings)settings) -> None :"""

    def apply_control(self, *args, **kwargs) -> None:
        """apply_control( (Vehicle)arg1, (VehicleControl)control) -> None :"""

    def apply_physics_control(self, *args, **kwargs) -> None:
        """apply_physics_control( (Vehicle)arg1, (VehiclePhysicsControl)physics_control) -> None :"""

    def close_door(self, *args, **kwargs) -> None:
        """close_door( (Vehicle)arg1, (VehicleDoor)door_idx) -> None :"""

    def enable_carsim(self, *args, **kwargs) -> None:
        """enable_carsim( (Vehicle)arg1 [, (str)simfile_path='']) -> None :"""

    def enable_chrono_physics(self, *args, **kwargs) -> None:
        """enable_chrono_physics( (Vehicle)arg1 [, (int)max_substeps=30 [, (float)max_substep_delta_time=0.002 [, (str)vehicle_json='' [, (str)powetrain_json='' [, (str)tire_json='' [, (str)base_json_path='']]]]]]) -> None :"""

    def get_ackermann_controller_settings(self, *args, **kwargs) -> AckermannControllerSettings:
        """get_ackermann_controller_settings( (Vehicle)arg1) -> AckermannControllerSettings :"""

    def get_control(self, *args, **kwargs) -> VehicleControl:
        """get_control( (Vehicle)arg1) -> VehicleControl :"""

    def get_failure_state(self, *args, **kwargs) -> VehicleFailureState:
        """get_failure_state( (Vehicle)arg1) -> VehicleFailureState :"""

    def get_light_state(self, *args, **kwargs) -> VehicleLightState:
        """get_light_state( (Vehicle)arg1) -> VehicleLightState :"""

    def get_physics_control(self, *args, **kwargs) -> VehiclePhysicsControl:
        """get_physics_control( (Vehicle)arg1) -> VehiclePhysicsControl :"""

    def get_speed_limit(self, *args, **kwargs) -> float:
        """get_speed_limit( (Vehicle)arg1) -> float :"""

    def get_telemetry_data(self, *args, **kwargs) -> VehicleTelemetryData:
        """get_telemetry_data( (Vehicle)arg1) -> VehicleTelemetryData :"""

    def get_traffic_light(self, *args, **kwargs) -> TrafficLight:
        """get_traffic_light( (Vehicle)arg1) -> TrafficLight :"""

    def get_traffic_light_state(self, *args, **kwargs) -> TrafficLightState:
        """get_traffic_light_state( (Vehicle)arg1) -> TrafficLightState :"""

    def get_vehicle_bone_world_transforms(self, *args, **kwargs) -> vector_of_transform:
        """get_vehicle_bone_world_transforms( (Vehicle)arg1) -> vector_of_transform :"""

    def get_wheel_pitch_angle(self, *args, **kwargs) -> float:
        """get_wheel_pitch_angle( (Vehicle)arg1, (VehicleWheelLocation)wheel_location) -> float :"""

    def get_wheel_steer_angle(self, *args, **kwargs) -> float:
        """get_wheel_steer_angle( (Vehicle)arg1, (VehicleWheelLocation)wheel_location) -> float :"""

    def is_at_traffic_light(self, *args, **kwargs) -> bool:
        """is_at_traffic_light( (Vehicle)arg1) -> bool :"""

    def open_door(self, *args, **kwargs) -> None:
        """open_door( (Vehicle)arg1, (VehicleDoor)door_idx) -> None :"""

    def restore_physx_physics(self, *args, **kwargs) -> None:
        """restore_physx_physics( (Vehicle)arg1) -> None :"""

    def set_autopilot(self, *args, **kwargs) -> None:
        """set_autopilot( (Vehicle)arg1 [, (bool)enabled=True [, (int)tm_port=8000]]) -> None :"""

    def set_light_state(self, *args, **kwargs) -> None:
        """set_light_state( (Vehicle)arg1, (VehicleLightState)light_state) -> None :"""

    def set_wheel_pitch_angle(self, *args, **kwargs) -> None:
        """set_wheel_pitch_angle( (Vehicle)arg1, (VehicleWheelLocation)arg2, (float)wheel_location) -> None :"""

    def set_wheel_steer_direction(self, *args, **kwargs) -> None:
        """set_wheel_steer_direction( (Vehicle)arg1, (VehicleWheelLocation)arg2, (float)wheel_location) -> None :"""

    def show_debug_telemetry(self, *args, **kwargs) -> None:
        """show_debug_telemetry( (Vehicle)arg1 [, (bool)enabled=True]) -> None :"""

    def use_carsim_road(self, *args, **kwargs) -> None:
        """use_carsim_road( (Vehicle)arg1, (bool)enabled) -> None :"""

    def __reduce__(self) -> Any:
        ...

class VehicleAckermannControl:
    __instance_size__: ClassVar[int] = ...
    acceleration: Incomplete
    jerk: Incomplete
    speed: Incomplete
    steer: Incomplete
    steer_speed: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)steer=0.0 [, (float)steer_speed=0.0 [, (float)speed=0.0 [, (float)acceleration=0.0 [, (float)jerk=0.0]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (VehicleAckermannControl)arg1, (VehicleAckermannControl)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (VehicleAckermannControl)arg1, (VehicleAckermannControl)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class VehicleControl:
    __instance_size__: ClassVar[int] = ...
    brake: Incomplete
    gear: Incomplete
    hand_brake: Incomplete
    manual_gear_shift: Incomplete
    reverse: Incomplete
    steer: Incomplete
    throttle: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)throttle=0.0 [, (float)steer=0.0 [, (float)brake=0.0 [, (bool)hand_brake=False [, (bool)reverse=False [, (bool)manual_gear_shift=False [, (GBufferTextureID)gear=0]]]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (VehicleControl)arg1, (VehicleControl)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (VehicleControl)arg1, (VehicleControl)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class VehicleDoor:
    All: ClassVar[VehicleDoor] = ...
    FL: ClassVar[VehicleDoor] = ...
    FR: ClassVar[VehicleDoor] = ...
    RL: ClassVar[VehicleDoor] = ...
    RR: ClassVar[VehicleDoor] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class VehicleFailureState:
    Engine: ClassVar[VehicleFailureState] = ...
    NONE: ClassVar[VehicleFailureState] = ...
    Rollover: ClassVar[VehicleFailureState] = ...
    TirePuncture: ClassVar[VehicleFailureState] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class VehicleLightState:
    All: ClassVar[VehicleLightState] = ...
    Brake: ClassVar[VehicleLightState] = ...
    Fog: ClassVar[VehicleLightState] = ...
    HighBeam: ClassVar[VehicleLightState] = ...
    Interior: ClassVar[VehicleLightState] = ...
    LeftBlinker: ClassVar[VehicleLightState] = ...
    LowBeam: ClassVar[VehicleLightState] = ...
    NONE: ClassVar[VehicleLightState] = ...
    Position: ClassVar[VehicleLightState] = ...
    Reverse: ClassVar[VehicleLightState] = ...
    RightBlinker: ClassVar[VehicleLightState] = ...
    Special1: ClassVar[VehicleLightState] = ...
    Special2: ClassVar[VehicleLightState] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class VehiclePhysicsControl:
    center_of_mass: Incomplete
    clutch_strength: Incomplete
    damping_rate_full_throttle: Incomplete
    damping_rate_zero_throttle_clutch_disengaged: Incomplete
    damping_rate_zero_throttle_clutch_engaged: Incomplete
    drag_coefficient: Incomplete
    final_ratio: Incomplete
    forward_gears: Incomplete
    gear_switch_time: Incomplete
    mass: Incomplete
    max_rpm: Incomplete
    moi: Incomplete
    steering_curve: Incomplete
    torque_curve: Incomplete
    use_gear_autobox: Incomplete
    use_sweep_wheel_collision: Incomplete
    wheels: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (VehiclePhysicsControl)arg1, (VehiclePhysicsControl)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (VehiclePhysicsControl)arg1, (VehiclePhysicsControl)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class VehicleTelemetryData:
    brake: Incomplete
    drag: Incomplete
    engine_rpm: Incomplete
    gear: Incomplete
    speed: Incomplete
    steer: Incomplete
    throttle: Incomplete
    wheels: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (VehicleTelemetryData)arg1, (VehicleTelemetryData)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (VehicleTelemetryData)arg1, (VehicleTelemetryData)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class VehicleWheelLocation:
    BL_Wheel: ClassVar[VehicleWheelLocation] = ...
    BR_Wheel: ClassVar[VehicleWheelLocation] = ...
    Back_Wheel: ClassVar[VehicleWheelLocation] = ...
    FL_Wheel: ClassVar[VehicleWheelLocation] = ...
    FR_Wheel: ClassVar[VehicleWheelLocation] = ...
    Front_Wheel: ClassVar[VehicleWheelLocation] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class Walker(Actor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def apply_control(self, *args, **kwargs) -> None:
        """apply_control( (Walker)arg1, (WalkerControl)control) -> None :"""

    def blend_pose(self, *args, **kwargs) -> None:
        """blend_pose( (Walker)arg1, (float)blend) -> None :"""

    def get_bones(self, *args, **kwargs) -> WalkerBoneControlOut:
        """get_bones( (Walker)arg1) -> WalkerBoneControlOut :"""

    def get_control(self, *args, **kwargs) -> WalkerControl:
        """get_control( (Walker)arg1) -> WalkerControl :"""

    def get_pose_from_animation(self, *args, **kwargs) -> None:
        """get_pose_from_animation( (Walker)arg1) -> None :"""

    def hide_pose(self, *args, **kwargs) -> None:
        """hide_pose( (Walker)arg1) -> None :"""

    def set_bones(self, *args, **kwargs) -> None:
        """set_bones( (Walker)arg1, (WalkerBoneControlIn)bones) -> None :"""

    def show_pose(self, *args, **kwargs) -> None:
        """show_pose( (Walker)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class WalkerAIController(Actor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def go_to_location(self, *args, **kwargs) -> None:
        """go_to_location( (WalkerAIController)arg1, (Location)destination) -> None :"""

    def set_max_speed(self, *args, **kwargs) -> None:
        """set_max_speed( (WalkerAIController)arg1, (float)speed) -> None :"""

    def start(self, *args, **kwargs) -> None:
        """start( (WalkerAIController)arg1) -> None :"""

    def stop(self, *args, **kwargs) -> None:
        """stop( (WalkerAIController)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class WalkerBoneControlIn:
    __instance_size__: ClassVar[int] = ...
    bone_transforms: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class WalkerBoneControlOut:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def bone_transforms(self) -> Any:
        ...

class WalkerControl:
    __instance_size__: ClassVar[int] = ...
    direction: Incomplete
    jump: Incomplete
    speed: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (Vector3D)direction=<carla.libcarla.Vector3D object at 0x0000015F8F128660> [, (float)speed=0.0 [, (bool)jump=False]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (WalkerControl)arg1, (WalkerControl)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (WalkerControl)arg1, (WalkerControl)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class Waypoint:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_junction(self, *args, **kwargs) -> Junction:
        """get_junction( (Waypoint)arg1) -> Junction :"""

    def get_landmarks(self, *args, **kwargs) -> list[Any]:
        """get_landmarks( (Waypoint)arg1, (float)distance [, (bool)stop_at_junction=False]) -> list :"""

    def get_landmarks_of_type(self, *args, **kwargs) -> list[Any]:
        """get_landmarks_of_type( (Waypoint)arg1, (float)distance, (str)type [, (bool)stop_at_junction=False]) -> list :"""

    def get_left_lane(self, *args, **kwargs) -> Waypoint:
        """get_left_lane( (Waypoint)arg1) -> Waypoint :"""

    def get_right_lane(self, *args, **kwargs) -> Waypoint:
        """get_right_lane( (Waypoint)arg1) -> Waypoint :"""

    def next(self, *args, **kwargs) -> list[Any]:
        """next( (Waypoint)arg1, (float)distance) -> list :"""

    def next_until_lane_end(self, *args, **kwargs) -> list[Any]:
        """next_until_lane_end( (Waypoint)arg1, (float)distance) -> list :"""

    def previous(self, *args, **kwargs) -> list[Any]:
        """previous( (Waypoint)arg1, (float)distance) -> list :"""

    def previous_until_lane_start(self, *args, **kwargs) -> list[Any]:
        """previous_until_lane_start( (Waypoint)arg1, (float)distance) -> list :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

    @property
    def is_intersection(self) -> Any:
        ...

    @property
    def is_junction(self) -> Any:
        ...

    @property
    def is_rht(self) -> Any:
        ...

    @property
    def junction_id(self) -> Any:
        ...

    @property
    def lane_change(self) -> Any:
        ...

    @property
    def lane_id(self) -> Any:
        ...

    @property
    def lane_type(self) -> Any:
        ...

    @property
    def lane_width(self) -> Any:
        ...

    @property
    def left_lane_marking(self) -> Any:
        ...

    @property
    def right_lane_marking(self) -> Any:
        ...

    @property
    def road_id(self) -> Any:
        ...

    @property
    def s(self) -> Any:
        ...

    @property
    def section_id(self) -> Any:
        ...

    @property
    def transform(self) -> Any:
        ...

class WeatherParameters:
    ClearNight: ClassVar[WeatherParameters] = ...
    ClearNoon: ClassVar[WeatherParameters] = ...
    ClearSunset: ClassVar[WeatherParameters] = ...
    CloudyNight: ClassVar[WeatherParameters] = ...
    CloudyNoon: ClassVar[WeatherParameters] = ...
    CloudySunset: ClassVar[WeatherParameters] = ...
    Default: ClassVar[WeatherParameters] = ...
    DustStorm: ClassVar[WeatherParameters] = ...
    HardRainNight: ClassVar[WeatherParameters] = ...
    HardRainNoon: ClassVar[WeatherParameters] = ...
    HardRainSunset: ClassVar[WeatherParameters] = ...
    MidRainSunset: ClassVar[WeatherParameters] = ...
    MidRainyNight: ClassVar[WeatherParameters] = ...
    MidRainyNoon: ClassVar[WeatherParameters] = ...
    SoftRainNight: ClassVar[WeatherParameters] = ...
    SoftRainNoon: ClassVar[WeatherParameters] = ...
    SoftRainSunset: ClassVar[WeatherParameters] = ...
    WetCloudyNight: ClassVar[WeatherParameters] = ...
    WetCloudyNoon: ClassVar[WeatherParameters] = ...
    WetCloudySunset: ClassVar[WeatherParameters] = ...
    WetNight: ClassVar[WeatherParameters] = ...
    WetNoon: ClassVar[WeatherParameters] = ...
    WetSunset: ClassVar[WeatherParameters] = ...
    __instance_size__: ClassVar[int] = ...
    cloudiness: Incomplete
    dust_storm: Incomplete
    fog_density: Incomplete
    fog_distance: Incomplete
    fog_falloff: Incomplete
    mie_scattering_scale: Incomplete
    precipitation: Incomplete
    precipitation_deposits: Incomplete
    rayleigh_scattering_scale: Incomplete
    scattering_intensity: Incomplete
    sun_altitude_angle: Incomplete
    sun_azimuth_angle: Incomplete
    wetness: Incomplete
    wind_intensity: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)cloudiness=0.0 [, (float)precipitation=0.0 [, (float)precipitation_deposits=0.0 [, (float)wind_intensity=0.0 [, (float)sun_azimuth_angle=0.0 [, (float)sun_altitude_angle=0.0 [, (float)fog_density=0.0 [, (float)fog_distance=0.0 [, (float)fog_falloff=0.0 [, (float)wetness=0.0 [, (float)scattering_intensity=0.0 [, (float)mie_scattering_scale=0.0 [, (float)rayleigh_scattering_scale=0.03310000151395798 [, (float)dust_storm=0.0]]]]]]]]]]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (WeatherParameters)arg1, (WeatherParameters)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (WeatherParameters)arg1, (WeatherParameters)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class WheelPhysicsControl:
    __instance_size__: ClassVar[int] = ...
    damping_rate: Incomplete
    lat_stiff_max_load: Incomplete
    lat_stiff_value: Incomplete
    long_stiff_value: Incomplete
    max_brake_torque: Incomplete
    max_handbrake_torque: Incomplete
    max_steer_angle: Incomplete
    position: Incomplete
    radius: Incomplete
    tire_friction: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)tire_friction=2.0 [, (float)damping_rate=0.25 [, (float)max_steer_angle=70.0 [, (float)radius=30.0 [, (float)max_brake_torque=1500.0 [, (float)max_handbrake_torque=3000.0 [, (float)lat_stiff_max_load=2.0 [, (float)lat_stiff_value=17.0 [, (float)long_stiff_value=1000.0 [, (Vector3D)position=<carla.libcarla.Vector3D object at 0x0000015F8F1286D0>]]]]]]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (WheelPhysicsControl)arg1, (WheelPhysicsControl)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (WheelPhysicsControl)arg1, (WheelPhysicsControl)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class WheelTelemetryData:
    __instance_size__: ClassVar[int] = ...
    lat_force: Incomplete
    lat_slip: Incomplete
    long_force: Incomplete
    long_slip: Incomplete
    normalized_lat_force: Incomplete
    normalized_long_force: Incomplete
    normalized_tire_load: Incomplete
    omega: Incomplete
    tire_friction: Incomplete
    tire_load: Incomplete
    torque: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)tire_friction=0.0 [, (float)lat_slip=0.0 [, (float)long_slip=0.0 [, (float)omega=0.0 [, (float)tire_load=0.0 [, (float)normalized_tire_load=0.0 [, (float)torque=0.0 [, (float)long_force=0.0 [, (float)lat_force=0.0 [, (float)normalized_long_force=0.0 [, (float)normalized_lat_force=0.0]]]]]]]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (WheelTelemetryData)arg1, (WheelTelemetryData)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (WheelTelemetryData)arg1, (WheelTelemetryData)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class World:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def apply_color_texture_to_object(self, *args, **kwargs) -> None:
        """apply_color_texture_to_object( (World)arg1, (str)object_name, (MaterialParameter)material_parameter, (TextureColor)texture) -> None :"""

    def apply_color_texture_to_objects(self, *args, **kwargs) -> None:
        """apply_color_texture_to_objects( (World)arg1, (list)objects_name_list, (MaterialParameter)material_parameter, (TextureColor)texture) -> None :"""

    def apply_float_color_texture_to_object(self, *args, **kwargs) -> None:
        """apply_float_color_texture_to_object( (World)arg1, (str)object_name, (MaterialParameter)material_parameter, (TextureFloatColor)texture) -> None :"""

    def apply_float_color_texture_to_objects(self, *args, **kwargs) -> None:
        """apply_float_color_texture_to_objects( (World)arg1, (list)objects_name_list, (MaterialParameter)material_parameter, (TextureFloatColor)texture) -> None :"""

    def apply_settings(self, *args, **kwargs) -> int:
        """apply_settings( (World)arg1, (WorldSettings)settings [, (float)seconds=0.0]) -> int :"""

    def apply_textures_to_object(self, *args, **kwargs) -> None:
        """apply_textures_to_object( (World)arg1, (str)object_name, (TextureColor)diffuse_texture, (TextureFloatColor)emissive_texture, (TextureFloatColor)normal_texture, (TextureFloatColor)ao_roughness_metallic_emissive_texture) -> None :"""

    def apply_textures_to_objects(self, *args, **kwargs) -> None:
        """apply_textures_to_objects( (World)arg1, (list)objects_name_list, (TextureColor)diffuse_texture, (TextureFloatColor)emissive_texture, (TextureFloatColor)normal_texture, (TextureFloatColor)ao_roughness_metallic_emissive_texture) -> None :"""

    def cast_ray(self, *args, **kwargs) -> list[Any]:
        """cast_ray( (World)arg1, (Location)initial_location, (Location)final_location) -> list :"""

    def enable_environment_objects(self, *args, **kwargs) -> None:
        """enable_environment_objects( (World)arg1, (object)env_objects_ids, (bool)enable) -> None :"""

    def freeze_all_traffic_lights(self, *args, **kwargs) -> None:
        """freeze_all_traffic_lights( (World)arg1, (bool)frozen) -> None :"""

    def get_actor(self, *args, **kwargs) -> Actor:
        """get_actor( (World)arg1, (int)actor_id) -> Actor :"""

    def get_actors(self, *args, **kwargs) -> ActorList:
        """get_actors( (World)arg1) -> ActorList :
get_actors( (World)arg1, (list)actor_ids) -> ActorList :"""

    def get_blueprint_library(self, *args, **kwargs) -> BlueprintLibrary:
        """get_blueprint_library( (World)arg1) -> BlueprintLibrary :"""

    def get_environment_objects(self, *args, **kwargs) -> list[Any]:
        """get_environment_objects( (World)arg1 [, (int)object_type=carla.libcarla.CityObjectLabel.Any]) -> list :"""

    def get_imui_sensor_gravity(self, *args, **kwargs) -> float:
        """get_imui_sensor_gravity( (World)arg1) -> float :"""

    def get_level_bbs(self, *args, **kwargs) -> list[Any]:
        """get_level_bbs( (World)arg1 [, (int)bb_type=carla.libcarla.CityObjectLabel.Any]) -> list :"""

    def get_lightmanager(self, *args, **kwargs) -> LightManager:
        """get_lightmanager( (World)arg1) -> LightManager :"""

    def get_map(self, *args, **kwargs) -> Map:
        """get_map( (World)arg1) -> Map :"""

    def get_names_of_all_objects(self, *args, **kwargs) -> list[Any]:
        """get_names_of_all_objects( (World)arg1) -> list :"""

    def get_random_location_from_navigation(self, *args, **kwargs) -> object:
        """get_random_location_from_navigation( (World)arg1) -> object :"""

    def get_settings(self, *args, **kwargs) -> WorldSettings:
        """get_settings( (World)arg1) -> WorldSettings :"""

    def get_snapshot(self, *args, **kwargs) -> WorldSnapshot:
        """get_snapshot( (World)arg1) -> WorldSnapshot :"""

    def get_spectator(self, *args, **kwargs) -> Actor:
        """get_spectator( (World)arg1) -> Actor :"""

    def get_traffic_light(self, *args, **kwargs) -> Actor:
        """get_traffic_light( (World)arg1, (Landmark)landmark) -> Actor :"""

    def get_traffic_light_from_opendrive_id(self, *args, **kwargs) -> Actor:
        """get_traffic_light_from_opendrive_id( (World)arg1, (str)traffic_light_id) -> Actor :"""

    def get_traffic_lights_from_waypoint(self, *args, **kwargs) -> list[Any]:
        """get_traffic_lights_from_waypoint( (World)arg1, (Waypoint)waypoint, (float)distance) -> list :"""

    def get_traffic_lights_in_junction(self, *args, **kwargs) -> list[Any]:
        """get_traffic_lights_in_junction( (World)arg1, (GBufferTextureID)junction_id) -> list :"""

    def get_traffic_sign(self, *args, **kwargs) -> Actor:
        """get_traffic_sign( (World)arg1, (Landmark)landmark) -> Actor :"""

    def get_vehicles_light_states(self, *args, **kwargs) -> dict[Any, Any]:
        """get_vehicles_light_states( (World)arg1) -> dict :"""

    def get_weather(self, *args, **kwargs) -> WeatherParameters:
        """get_weather( (World)arg1) -> WeatherParameters :"""

    def ground_projection(self, *args, **kwargs) -> object:
        """ground_projection( (World)arg1, (Location)location [, (float)search_distance=10000.0]) -> object :"""

    def load_map_layer(self, *args, **kwargs) -> None:
        """load_map_layer( (World)arg1, (MapLayer)map_layers) -> None :"""

    def on_tick(self, *args, **kwargs) -> int:
        """on_tick( (World)arg1, (object)callback) -> int :"""

    def project_point(self, *args, **kwargs) -> object:
        """project_point( (World)arg1, (Location)location, (Vector3D)direction [, (float)search_distance=10000.0]) -> object :"""

    def remove_on_tick(self, *args, **kwargs) -> None:
        """remove_on_tick( (World)arg1, (int)callback_id) -> None :"""

    def reset_all_traffic_lights(self, *args, **kwargs) -> None:
        """reset_all_traffic_lights( (World)arg1) -> None :"""

    def set_annotations_traverse_translucency(self, *args, **kwargs) -> None:
        """set_annotations_traverse_translucency( (World)arg1, (bool)enable) -> None :"""

    def set_imui_sensor_gravity(self, *args, **kwargs) -> None:
        """set_imui_sensor_gravity( (World)arg1, (float)NewIMUISensorGravity) -> None :"""

    def set_pedestrians_cross_factor(self, *args, **kwargs) -> None:
        """set_pedestrians_cross_factor( (World)arg1, (float)percentage) -> None :"""

    def set_pedestrians_seed(self, *args, **kwargs) -> None:
        """set_pedestrians_seed( (World)arg1, (int)seed) -> None :"""

    def set_weather(self, *args, **kwargs) -> None:
        """set_weather( (World)arg1, (WeatherParameters)arg2) -> None :"""

    def spawn_actor(self, *args, **kwargs) -> Actor:
        """spawn_actor( (World)arg1, (ActorBlueprint)blueprint, (Transform)transform [, (Actor)attach_to=None [, (AttachmentType)attachment_type=carla.libcarla.AttachmentType.Rigid [, (str)bone='']]]) -> Actor :"""

    def tick(self, *args, **kwargs) -> int:
        """tick( (World)arg1 [, (float)seconds=0.0]) -> int :"""

    def try_spawn_actor(self, *args, **kwargs) -> Actor:
        """try_spawn_actor( (World)arg1, (ActorBlueprint)blueprint, (Transform)transform [, (Actor)attach_to=None [, (AttachmentType)attachment_type=carla.libcarla.AttachmentType.Rigid [, (str)bone='']]]) -> Actor :"""

    def unload_map_layer(self, *args, **kwargs) -> None:
        """unload_map_layer( (World)arg1, (MapLayer)map_layers) -> None :"""

    def wait_for_tick(self, *args, **kwargs) -> WorldSnapshot:
        """wait_for_tick( (World)arg1 [, (float)seconds=0.0]) -> WorldSnapshot :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def debug(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

class WorldSettings:
    __instance_size__: ClassVar[int] = ...
    actor_active_distance: Incomplete
    deterministic_ragdolls: Incomplete
    fixed_delta_seconds: Incomplete
    max_culling_distance: Incomplete
    max_substep_delta_time: Incomplete
    max_substeps: Incomplete
    no_rendering_mode: Incomplete
    spectator_as_ego: Incomplete
    substepping: Incomplete
    synchronous_mode: Incomplete
    tile_stream_distance: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (bool)synchronous_mode=False [, (bool)no_rendering_mode=False [, (float)fixed_delta_seconds=0.0 [, (bool)substepping=True [, (float)max_substep_delta_time=0.01 [, (GBufferTextureID)max_substeps=10 [, (float)max_culling_distance=0.0 [, (bool)deterministic_ragdolls=False [, (float)tile_stream_distance=3000.0 [, (float)actor_active_distance=2000.0 [, (bool)spectator_as_ego=True]]]]]]]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (WorldSettings)arg1, (WorldSettings)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (WorldSettings)arg1, (WorldSettings)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class WorldSnapshot:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def find(self, *args, **kwargs) -> object:
        """find( (WorldSnapshot)arg1, (int)actor_id) -> object :"""

    def has_actor(self, *args, **kwargs) -> bool:
        """has_actor( (WorldSnapshot)arg1, (int)actor_id) -> bool :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (WorldSnapshot)arg1, (WorldSnapshot)arg2) -> bool :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (WorldSnapshot)arg1) -> int :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (WorldSnapshot)arg1, (WorldSnapshot)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def delta_seconds(self) -> Any:
        ...

    @property
    def elapsed_seconds(self) -> Any:
        ...

    @property
    def frame(self) -> Any:
        ...

    @property
    def frame_count(self) -> Any:
        ...

    @property
    def id(self) -> Any:
        ...

    @property
    def platform_timestamp(self) -> Any:
        ...

    @property
    def timestamp(self) -> Any:
        ...

class bone_transform:
    __instance_size__: ClassVar[int] = ...
    name: Incomplete
    transform: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class bone_transform_out:
    __instance_size__: ClassVar[int] = ...
    component: Incomplete
    name: Incomplete
    relative: Incomplete
    world: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (bone_transform_out)arg1, (bone_transform_out)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (bone_transform_out)arg1, (bone_transform_out)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class vector_of_bones:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (vector_of_bones)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (vector_of_bones)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (vector_of_bones)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (vector_of_bones)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (vector_of_bones)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (vector_of_bones)arg1, (object)arg2, (object)arg3) -> None :"""

class vector_of_bones_out:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (vector_of_bones_out)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (vector_of_bones_out)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (vector_of_bones_out)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (vector_of_bones_out)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (vector_of_bones_out)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (vector_of_bones_out)arg1, (object)arg2, (object)arg3) -> None :"""

class vector_of_gears:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (vector_of_gears)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (vector_of_gears)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (vector_of_gears)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (vector_of_gears)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (vector_of_gears)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (vector_of_gears)arg1, (object)arg2, (object)arg3) -> None :"""

class vector_of_ints:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (vector_of_ints)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (vector_of_ints)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (vector_of_ints)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (vector_of_ints)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (vector_of_ints)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (vector_of_ints)arg1, (object)arg2, (object)arg3) -> None :"""

class vector_of_transform:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (vector_of_transform)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (vector_of_transform)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (vector_of_transform)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (vector_of_transform)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (vector_of_transform)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (vector_of_transform)arg1, (object)arg2, (object)arg3) -> None :"""

class vector_of_vector2D:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (vector_of_vector2D)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (vector_of_vector2D)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (vector_of_vector2D)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (vector_of_vector2D)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (vector_of_vector2D)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (vector_of_vector2D)arg1, (object)arg2, (object)arg3) -> None :"""

class vector_of_wheels:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (vector_of_wheels)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (vector_of_wheels)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (vector_of_wheels)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (vector_of_wheels)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (vector_of_wheels)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (vector_of_wheels)arg1, (object)arg2, (object)arg3) -> None :"""

class vector_of_wheels_telemetry:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (vector_of_wheels_telemetry)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (vector_of_wheels_telemetry)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (vector_of_wheels_telemetry)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (vector_of_wheels_telemetry)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (object)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (object)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (vector_of_wheels_telemetry)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (vector_of_wheels_telemetry)arg1, (object)arg2, (object)arg3) -> None :"""
