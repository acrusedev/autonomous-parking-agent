# Generated from CARLA 1.0; incomplete argument and property types.
from _typeshed import Incomplete
from typing import Any, ClassVar, overload

class Acceleration(Vector3D):
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0.0 [, (float)y=0.0 [, (float)z=0.0]]]) -> None :
__init__( (object)arg1, (Vector3D)rhs) -> None :"""

    def __reduce__(self) -> Any:
        ...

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

    def add_force_at_location(self, *args, **kwargs) -> None:
        """add_force_at_location( (Actor)arg1, (Vector3D)force, (Location)location) -> None :"""

    def add_impulse(self, *args, **kwargs) -> None:
        """add_impulse( (Actor)arg1, (Vector3D)impulse) -> None :"""

    def add_impulse_at_location(self, *args, **kwargs) -> None:
        """add_impulse_at_location( (Actor)arg1, (Vector3D)impulse, (Location)location) -> None :"""

    def add_torque(self, *args, **kwargs) -> None:
        """add_torque( (Actor)arg1, (Vector3D)torque) -> None :"""

    def apply_texture(self, *args, **kwargs) -> None:
        """apply_texture( (Actor)arg1, (MaterialParameter)material_parameter, (object)texture) -> None :"""

    def destroy(self, *args, **kwargs) -> bool:
        """destroy( (Actor)arg1) -> bool :"""

    def disable_constant_acceleration(self, *args, **kwargs) -> None:
        """disable_constant_acceleration( (Actor)arg1) -> None :"""

    def disable_constant_velocity(self, *args, **kwargs) -> None:
        """disable_constant_velocity( (Actor)arg1) -> None :"""

    def enable_constant_acceleration(self, *args, **kwargs) -> None:
        """enable_constant_acceleration( (Actor)arg1, (Vector3D)acceleration) -> None :"""

    def enable_constant_velocity(self, *args, **kwargs) -> None:
        """enable_constant_velocity( (Actor)arg1, (Vector3D)velocity) -> None :"""

    def get_acceleration(self, *args, **kwargs) -> Vector3D:
        """get_acceleration( (Actor)arg1) -> Vector3D :"""

    def get_actor_class_name(self, *args, **kwargs) -> str:
        """get_actor_class_name( (Actor)arg1) -> str :"""

    def get_actor_name(self, *args, **kwargs) -> str:
        """get_actor_name( (Actor)arg1) -> str :"""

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
    def actor_state(self) -> ActorState:
        """None( (carla.Actor)arg1) -> carla.ActorState :
None( (carla.Actor)arg1) -> carla.ActorState :"""

    @property
    def attributes(self) -> dict[Any, Any]:
        """None( (carla.Actor)arg1) -> dict :
None( (carla.Actor)arg1) -> dict :"""

    @property
    def bounding_box(self) -> BoundingBox:
        """None( (carla.Actor)arg1) -> carla.BoundingBox :
None( (carla.Actor)arg1) -> carla.BoundingBox :"""

    @property
    def id(self) -> int:
        """None( (carla.Actor)arg1) -> int :
None( (carla.Actor)arg1) -> int :"""

    @property
    def is_active(self) -> bool:
        """None( (carla.Actor)arg1) -> bool :
None( (carla.Actor)arg1) -> bool :"""

    @property
    def is_alive(self) -> bool:
        """None( (carla.Actor)arg1) -> bool :
None( (carla.Actor)arg1) -> bool :"""

    @property
    def parent(self) -> Actor:
        """None( (carla.Actor)arg1) -> carla.Actor :
None( (carla.Actor)arg1) -> carla.Actor :"""

    @property
    def semantic_tags(self) -> list[Any]:
        """None( (carla.Actor)arg1) -> list :
None( (carla.Actor)arg1) -> list :"""

    @property
    def type_id(self) -> str:
        """None( (carla.Actor)arg1) -> str :
None( (carla.Actor)arg1) -> str :"""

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
    def id(self) -> str:
        """None( (carla.ActorAttribute)arg1) -> str :
None( (carla.ActorAttribute)arg1) -> str :"""

    @property
    def is_modifiable(self) -> bool:
        """None( (carla.ActorAttribute)arg1) -> bool :
None( (carla.ActorAttribute)arg1) -> bool :"""

    @property
    def recommended_values(self) -> list[Any]:
        """None( (carla.ActorAttribute)arg1) -> list :
None( (carla.ActorAttribute)arg1) -> list :"""

    @property
    def type(self) -> ActorAttributeType:
        """None( (carla.ActorAttribute)arg1) -> carla.ActorAttributeType :
None( (carla.ActorAttribute)arg1) -> carla.ActorAttributeType :"""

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
        """__iter__( (ActorBlueprint)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (ActorBlueprint)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def id(self) -> str:
        """None( (carla.ActorBlueprint)arg1) -> str :
None( (carla.ActorBlueprint)arg1) -> str :"""

    @property
    def tags(self) -> list[Any]:
        """None( (carla.ActorBlueprint)arg1) -> list :
None( (carla.ActorBlueprint)arg1) -> list :"""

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
        """__iter__( (ActorList)arg1) -> object :"""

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
    def id(self) -> int:
        """None( (carla.ActorSnapshot)arg1) -> int :
None( (carla.ActorSnapshot)arg1) -> int :"""

class ActorState:
    Active: ClassVar[ActorState] = ...
    Invalid: ClassVar[ActorState] = ...
    names: ClassVar[dict] = ...
    values: ClassVar[dict] = ...

class AngularVelocity(Vector3D):
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0.0 [, (float)y=0.0 [, (float)z=0.0]]]) -> None :
__init__( (object)arg1, (Vector3D)rhs) -> None :"""

    def __reduce__(self) -> Any:
        ...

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
        """__iter__( (BlueprintLibrary)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (BlueprintLibrary)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

class BoneTransformDataIn:
    __instance_size__: ClassVar[int] = ...
    name: Incomplete
    transform: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def __reduce__(self) -> Any:
        ...

class BoneTransformDataOut:
    __instance_size__: ClassVar[int] = ...
    component: Incomplete
    name: Incomplete
    relative: Incomplete
    world: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (BoneTransformDataOut)arg1, (BoneTransformDataOut)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (BoneTransformDataOut)arg1, (BoneTransformDataOut)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class BoundingBox:
    __instance_size__: ClassVar[int] = ...
    extent: Incomplete
    location: Incomplete
    rotation: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__([  (object)location=<carla.Location object at 0x0000022E774D36F0> [, (Location)extent=<carla.Vector3D object at 0x0000022E774D38B0> [, (Vector3D)rotation=<carla.Rotation object at 0x0000022E774D3990>]]]) -> None :"""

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

class CAMEvent(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_message_count(self, *args, **kwargs) -> int:
        """get_message_count( (CAMEvent)arg1) -> int :"""

    def __getitem__(self, index) -> CAMMessage:
        """__getitem__( (CAMEvent)arg1, (int)arg2) -> CAMMessage :"""

    def __iter__(self) -> object:
        """__iter__( (CAMEvent)arg1) -> object :"""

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
    Rock: ClassVar[CityObjectLabel] = ...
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
        """generate_opendrive_world( (Client)arg1, (str)opendrive [, (OpendriveGenerationParameters)parameters=<carla.OpendriveGenerationParameters object at 0x0000022E77515A20> [, (bool)reset_settings=True]]) -> World :"""

    def get_available_maps(self, *args, **kwargs) -> list[Any]:
        """get_available_maps( (Client)arg1) -> list :"""

    def get_client_version(self, *args, **kwargs) -> str:
        """get_client_version( (Client)arg1) -> str :"""

    def get_content_packs(self, *args, **kwargs) -> list[Any]:
        """get_content_packs( (Client)arg1) -> list :"""

    def get_required_files(self, *args, **kwargs) -> list[Any]:
        """get_required_files( (Client)arg1 [, (str)folder='' [, (bool)download=True]]) -> list :"""

    def get_server_version(self, *args, **kwargs) -> str:
        """get_server_version( (Client)arg1) -> str :"""

    def get_trafficmanager(self, *args, **kwargs) -> TrafficManager:
        """get_trafficmanager( (Client)arg1 [, (int)port=8000]) -> TrafficManager :"""

    def get_world(self, *args, **kwargs) -> World:
        """get_world( (Client)arg1) -> World :"""

    def load_world(self, *args, **kwargs) -> World:
        """load_world( (Client)arg1, (str)map_name [, (bool)reset_settings=True [, (MapLayer)map_layers=carla.MapLayer.All]]) -> World :"""

    def load_world_if_different(self, *args, **kwargs) -> World:
        """load_world_if_different( (Client)arg1, (str)map_name [, (bool)reset_settings=True [, (MapLayer)map_layers=carla.MapLayer.All]]) -> World :"""

    def mount_content_pack(self, *args, **kwargs) -> ContentPackInfo:
        """mount_content_pack( (Client)arg1, (str)path) -> ContentPackInfo :"""

    def reload_world(self, *args, **kwargs) -> World:
        """reload_world( (Client)arg1 [, (bool)reset_settings=True]) -> World :"""

    def replay_file(self, *args, **kwargs) -> str:
        """replay_file( (Client)arg1, (str)name, (float)time_start, (float)duration, (int)follow_id [, (bool)replay_sensors=False [, (bool)replay_weather=False [, (Transform)offset=<carla.Transform object at 0x0000022E78D875C0> [, (str)map_override='']]]]) -> str :"""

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
        """start_recorder( (Client)arg1, (str)name [, (bool)additional_data=False [, (bool)stop_replayer=True]]) -> str :"""

    def stop_recorder(self, *args, **kwargs) -> None:
        """stop_recorder( (Client)arg1) -> None :"""

    def stop_replayer(self, *args, **kwargs) -> None:
        """stop_replayer( (Client)arg1, (bool)keep_actors) -> None :"""

    def unmount_content_pack(self, *args, **kwargs) -> bool:
        """unmount_content_pack( (Client)arg1, (str)name) -> bool :"""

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
    def actor(self) -> Actor:
        """None( (carla.CollisionEvent)arg1) -> carla.Actor :
None( (carla.CollisionEvent)arg1) -> carla.Actor :"""

    @property
    def normal_impulse(self) -> Vector3D:
        """None( (carla.CollisionEvent)arg1) -> carla.Vector3D :
None( (carla.CollisionEvent)arg1) -> carla.Vector3D :"""

    @property
    def other_actor(self) -> Actor:
        """None( (carla.CollisionEvent)arg1) -> carla.Actor :
None( (carla.CollisionEvent)arg1) -> carla.Actor :"""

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

class ContentPackInfo:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def base_release(self) -> str:
        """None( (carla.ContentPackInfo)arg1) -> str :
None( (carla.ContentPackInfo)arg1) -> str :"""

    @property
    def maps(self) -> list[Any]:
        """None( (carla.ContentPackInfo)arg1) -> list :
None( (carla.ContentPackInfo)arg1) -> list :"""

    @property
    def mounted(self) -> bool:
        """None( (carla.ContentPackInfo)arg1) -> bool :
None( (carla.ContentPackInfo)arg1) -> bool :"""

    @property
    def name(self) -> str:
        """None( (carla.ContentPackInfo)arg1) -> str :
None( (carla.ContentPackInfo)arg1) -> str :"""

    @property
    def path(self) -> str:
        """None( (carla.ContentPackInfo)arg1) -> str :
None( (carla.ContentPackInfo)arg1) -> str :"""

    @property
    def version(self) -> str:
        """None( (carla.ContentPackInfo)arg1) -> str :
None( (carla.ContentPackInfo)arg1) -> str :"""

class CustomV2XBytes:
    __instance_size__: ClassVar[int] = ...
    data_size: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def get(self, *args, **kwargs) -> dict[Any, Any]:
        """get( (CustomV2XBytes)arg1) -> dict :"""

    def get_bytes(self, *args, **kwargs) -> object:
        """get_bytes( (CustomV2XBytes)arg1) -> object :"""

    def get_string(self, *args, **kwargs) -> str:
        """get_string( (CustomV2XBytes)arg1) -> str :"""

    def max_data_size(self, *args, **kwargs) -> int:
        """max_data_size( (CustomV2XBytes)arg1) -> int :"""

    def set_bytes(self, *args, **kwargs) -> None:
        """set_bytes( (CustomV2XBytes)arg1, (object)bytes) -> None :"""

    def set_string(self, *args, **kwargs) -> None:
        """set_string( (CustomV2XBytes)arg1, (str)string) -> None :"""

    def __reduce__(self) -> Any:
        ...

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
        """__iter__( (CustomV2XEvent)arg1) -> object :"""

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
    def pol(self) -> bool:
        """None( (carla.DVSEvent)arg1) -> bool :
None( (carla.DVSEvent)arg1) -> bool :"""

    @property
    def t(self) -> int:
        """None( (carla.DVSEvent)arg1) -> int :
None( (carla.DVSEvent)arg1) -> int :"""

    @property
    def x(self) -> int:
        """None( (carla.DVSEvent)arg1) -> int :
None( (carla.DVSEvent)arg1) -> int :"""

    @property
    def y(self) -> int:
        """None( (carla.DVSEvent)arg1) -> int :
None( (carla.DVSEvent)arg1) -> int :"""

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
        """__iter__( (DVSEventArray)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (DVSEventArray)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (DVSEventArray)arg1, (int)arg2, (DVSEvent)arg3) -> None :"""

    @property
    def fov(self) -> float:
        """None( (carla.DVSEventArray)arg1) -> float :
None( (carla.DVSEventArray)arg1) -> float :"""

    @property
    def height(self) -> int:
        """None( (carla.DVSEventArray)arg1) -> int :
None( (carla.DVSEventArray)arg1) -> int :"""

    @property
    def raw_data(self) -> object:
        """None( (carla.DVSEventArray)arg1) -> object :
None( (carla.DVSEventArray)arg1) -> object :"""

    @property
    def width(self) -> int:
        """None( (carla.DVSEventArray)arg1) -> int :
None( (carla.DVSEventArray)arg1) -> int :"""

class DebugHelper:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def clear_debug_shape(self, *args, **kwargs) -> None:
        """clear_debug_shape( (DebugHelper)arg1) -> None :"""

    def clear_debug_string(self, *args, **kwargs) -> None:
        """clear_debug_string( (DebugHelper)arg1) -> None :"""

    def draw_arrow(self, *args, **kwargs) -> None:
        """draw_arrow( (DebugHelper)arg1, (Location)begin, (Location)end [, (float)thickness=0.10000000149011612 [, (float)arrow_size=0.10000000149011612 [, (Color)color=<carla.Color object at 0x0000022E774D3D80> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]]) -> None :"""

    def draw_box(self, *args, **kwargs) -> None:
        """draw_box( (DebugHelper)arg1, (BoundingBox)box, (Rotation)rotation [, (float)thickness=0.10000000149011612 [, (Color)color=<carla.Color object at 0x0000022E774D3E60> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_line(self, *args, **kwargs) -> None:
        """draw_line( (DebugHelper)arg1, (Location)begin, (Location)end [, (float)thickness=0.10000000149011612 [, (Color)color=<carla.Color object at 0x0000022E774D3AE0> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_point(self, *args, **kwargs) -> None:
        """draw_point( (DebugHelper)arg1, (Location)location [, (float)size=0.10000000149011612 [, (Color)color=<carla.Color object at 0x0000022E774D3C30> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def draw_string(self, *args, **kwargs) -> None:
        """draw_string( (DebugHelper)arg1, (Location)location, (str)text [, (bool)draw_shadow=False [, (Color)color=<carla.Color object at 0x0000022E774D3F40> [, (float)life_time=-1.0 [, (bool)persistent_lines=True]]]]) -> None :"""

    def __reduce__(self) -> Any:
        ...

class DistanceImage(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __getitem__(self, index) -> float:
        """__getitem__( (DistanceImage)arg1, (int)arg2) -> float :"""

    def __len__(self) -> int:
        """__len__( (DistanceImage)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (DistanceImage)arg1, (int)arg2, (float)arg3) -> None :"""

    @property
    def fov(self) -> float:
        """None( (carla.DistanceImage)arg1) -> float :
None( (carla.DistanceImage)arg1) -> float :"""

    @property
    def height(self) -> int:
        """None( (carla.DistanceImage)arg1) -> int :
None( (carla.DistanceImage)arg1) -> int :"""

    @property
    def raw_data(self) -> object:
        """None( (carla.DistanceImage)arg1) -> object :
None( (carla.DistanceImage)arg1) -> object :"""

    @property
    def width(self) -> int:
        """None( (carla.DistanceImage)arg1) -> int :
None( (carla.DistanceImage)arg1) -> int :"""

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
    def fov(self) -> float:
        """None( (carla.FakeImage)arg1) -> float :
None( (carla.FakeImage)arg1) -> float :"""

    @property
    def height(self) -> int:
        """None( (carla.FakeImage)arg1) -> int :
None( (carla.FakeImage)arg1) -> int :"""

    @property
    def raw_data(self) -> object:
        """None( (carla.FakeImage)arg1) -> object :
None( (carla.FakeImage)arg1) -> object :"""

    @property
    def width(self) -> int:
        """None( (carla.FakeImage)arg1) -> int :
None( (carla.FakeImage)arg1) -> int :"""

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

class GeoEllipsoid:
    __instance_size__: ClassVar[int] = ...
    a: Incomplete
    f_inv: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)a=6378137.0 [, (float)f_inv=inf]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (GeoEllipsoid)arg1, (GeoEllipsoid)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (GeoEllipsoid)arg1, (GeoEllipsoid)arg2) -> bool :"""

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

class GeoOffsetTransform:
    __instance_size__: ClassVar[int] = ...
    offset_cos_h: Incomplete
    offset_sin_h: Incomplete
    offset_x: Incomplete
    offset_y: Incomplete
    offset_z: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)offset_x=0.0 [, (float)offset_y=0.0 [, (float)offset_z=0.0 [, (float)offset_hdg=0.0]]]]) -> None :"""

    def ApplyTransformation(self, *args, **kwargs) -> Location:
        """ApplyTransformation( (GeoOffsetTransform)arg1, (Location)location) -> Location :"""

    def apply_transform(self, *args, **kwargs) -> Location:
        """apply_transform( (GeoOffsetTransform)arg1, (Location)location) -> Location :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (GeoOffsetTransform)arg1, (GeoOffsetTransform)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class GeoProjectionLCC2SP:
    __instance_size__: ClassVar[int] = ...
    lat_0: Incomplete
    lat_1: Incomplete
    lat_2: Incomplete
    lon_0: Incomplete
    x_0: Incomplete
    y_0: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)lat_0=0.0 [, (float)lat_1=0.0 [, (float)lat_2=0.0 [, (float)lon_0=0.0 [, (float)x_0=0.0 [, (float)y_0=0.0 [, (GeoEllipsoid)ellps=<carla.GeoEllipsoid object at 0x0000022E774D3BC0>]]]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (GeoProjectionLCC2SP)arg1, (GeoProjectionLCC2SP)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (GeoProjectionLCC2SP)arg1, (GeoProjectionLCC2SP)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class GeoProjectionTM:
    __instance_size__: ClassVar[int] = ...
    k: Incomplete
    lat_0: Incomplete
    lon_0: Incomplete
    x_0: Incomplete
    y_0: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)lat_0=0.0 [, (float)lon_0=0.0 [, (float)k=1.0 [, (float)x_0=0.0 [, (float)y_0=0.0 [, (GeoEllipsoid)ellps=<carla.GeoEllipsoid object at 0x0000022E774D3A00>]]]]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (GeoProjectionTM)arg1, (GeoProjectionTM)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (GeoProjectionTM)arg1, (GeoProjectionTM)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class GeoProjectionUTM:
    __instance_size__: ClassVar[int] = ...
    ellps: Incomplete
    north: Incomplete
    offset: Incomplete
    zone: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (GBufferTextureID)zone=31 [, (bool)north=True [, (GeoEllipsoid)ellps=<carla.GeoEllipsoid object at 0x0000022E774D3A70>]]]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (GeoProjectionUTM)arg1, (GeoProjectionUTM)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (GeoProjectionUTM)arg1, (GeoProjectionUTM)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class GeoProjectionWebMerc:
    __instance_size__: ClassVar[int] = ...
    ellps: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (GeoEllipsoid)ellps=<carla.GeoEllipsoid object at 0x0000022E774D3B50>]) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (GeoProjectionWebMerc)arg1, (GeoProjectionWebMerc)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (GeoProjectionWebMerc)arg1, (GeoProjectionWebMerc)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class GnssMeasurement(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def altitude(self) -> float:
        """None( (carla.GnssMeasurement)arg1) -> float :
None( (carla.GnssMeasurement)arg1) -> float :"""

    @property
    def latitude(self) -> float:
        """None( (carla.GnssMeasurement)arg1) -> float :
None( (carla.GnssMeasurement)arg1) -> float :"""

    @property
    def longitude(self) -> float:
        """None( (carla.GnssMeasurement)arg1) -> float :
None( (carla.GnssMeasurement)arg1) -> float :"""

class IMUMeasurement(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def accelerometer(self) -> Vector3D:
        """None( (carla.IMUMeasurement)arg1) -> carla.Vector3D :
None( (carla.IMUMeasurement)arg1) -> carla.Vector3D :"""

    @property
    def compass(self) -> float:
        """None( (carla.IMUMeasurement)arg1) -> float :
None( (carla.IMUMeasurement)arg1) -> float :"""

    @property
    def gyroscope(self) -> Vector3D:
        """None( (carla.IMUMeasurement)arg1) -> carla.Vector3D :
None( (carla.IMUMeasurement)arg1) -> carla.Vector3D :"""

class Image(SensorData):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def convert(self, *args, **kwargs) -> None:
        """convert( (Image)arg1, (ColorConverter)color_converter) -> None :"""

    def save_to_disk(self, *args, **kwargs) -> str:
        """save_to_disk( (Image)arg1, (str)path [, (ColorConverter)color_converter=carla.ColorConverter.Raw]) -> str :"""

    def __getitem__(self, index) -> Color:
        """__getitem__( (Image)arg1, (int)arg2) -> Color :"""

    def __iter__(self) -> object:
        """__iter__( (Image)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (Image)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (Image)arg1, (int)arg2, (Color)arg3) -> None :"""

    @property
    def fov(self) -> float:
        """None( (carla.Image)arg1) -> float :
None( (carla.Image)arg1) -> float :"""

    @property
    def height(self) -> int:
        """None( (carla.Image)arg1) -> int :
None( (carla.Image)arg1) -> int :"""

    @property
    def raw_data(self) -> object:
        """None( (carla.Image)arg1) -> object :
None( (carla.Image)arg1) -> object :"""

    @property
    def width(self) -> int:
        """None( (carla.Image)arg1) -> int :
None( (carla.Image)arg1) -> int :"""

class Junction:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_adjacent_roads(self, *args, **kwargs) -> list[Any]:
        """get_adjacent_roads( (Junction)arg1) -> list :"""

    def get_connecting_roads(self, *args, **kwargs) -> list[Any]:
        """get_connecting_roads( (Junction)arg1) -> list :"""

    def get_entry_lanes(self, *args, **kwargs) -> list[Any]:
        """get_entry_lanes( (Junction)arg1 [, (LaneType)lane_type=carla.LaneType.Driving]) -> list :"""

    def get_entry_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_entry_waypoints( (Junction)arg1 [, (LaneType)lane_type=carla.LaneType.Driving]) -> list :"""

    def get_exit_lanes(self, *args, **kwargs) -> list[Any]:
        """get_exit_lanes( (Junction)arg1 [, (LaneType)lane_type=carla.LaneType.Driving]) -> list :"""

    def get_exit_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_exit_waypoints( (Junction)arg1 [, (LaneType)lane_type=carla.LaneType.Driving]) -> list :"""

    def get_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_waypoints( (Junction)arg1, (LaneType)arg2) -> list :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def bounding_box(self) -> BoundingBox:
        """None( (carla.Junction)arg1) -> carla.BoundingBox :
None( (carla.Junction)arg1) -> carla.BoundingBox :"""

    @property
    def id(self) -> int:
        """None( (carla.Junction)arg1) -> int :
None( (carla.Junction)arg1) -> int :"""

class LabelledPoint:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def __reduce__(self) -> Any:
        ...

    @property
    def label(self) -> CityObjectLabel:
        """None( (carla.LabelledPoint)arg1) -> carla.CityObjectLabel :
None( (carla.LabelledPoint)arg1) -> carla.CityObjectLabel :"""

    @property
    def location(self) -> Location:
        """None( (carla.LabelledPoint)arg1) -> carla.Location :
None( (carla.LabelledPoint)arg1) -> carla.Location :"""

class Landmark:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_lane_validities(self, *args, **kwargs) -> list[Any]:
        """get_lane_validities( (Landmark)arg1) -> list :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def country(self) -> str:
        """None( (carla.Landmark)arg1) -> str :
None( (carla.Landmark)arg1) -> str :"""

    @property
    def distance(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def h_offset(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def height(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def id(self) -> str:
        """None( (carla.Landmark)arg1) -> str :
None( (carla.Landmark)arg1) -> str :"""

    @property
    def is_dynamic(self) -> bool:
        """None( (carla.Landmark)arg1) -> bool :
None( (carla.Landmark)arg1) -> bool :"""

    @property
    def name(self) -> str:
        """None( (carla.Landmark)arg1) -> str :
None( (carla.Landmark)arg1) -> str :"""

    @property
    def orientation(self) -> LandmarkOrientation:
        """None( (carla.Landmark)arg1) -> carla.LandmarkOrientation :
None( (carla.Landmark)arg1) -> carla.LandmarkOrientation :"""

    @property
    def pitch(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def road_id(self) -> int:
        """None( (carla.Landmark)arg1) -> int :
None( (carla.Landmark)arg1) -> int :"""

    @property
    def roll(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def s(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def sub_type(self) -> str:
        """None( (carla.Landmark)arg1) -> str :
None( (carla.Landmark)arg1) -> str :"""

    @property
    def t(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def text(self) -> str:
        """None( (carla.Landmark)arg1) -> str :
None( (carla.Landmark)arg1) -> str :"""

    @property
    def transform(self) -> Transform:
        """None( (carla.Landmark)arg1) -> carla.Transform :
None( (carla.Landmark)arg1) -> carla.Transform :"""

    @property
    def type(self) -> str:
        """None( (carla.Landmark)arg1) -> str :
None( (carla.Landmark)arg1) -> str :"""

    @property
    def unit(self) -> str:
        """None( (carla.Landmark)arg1) -> str :
None( (carla.Landmark)arg1) -> str :"""

    @property
    def value(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def waypoint(self) -> Waypoint:
        """None( (carla.Landmark)arg1) -> carla.Waypoint :
None( (carla.Landmark)arg1) -> carla.Waypoint :"""

    @property
    def width(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

    @property
    def z_offset(self) -> float:
        """None( (carla.Landmark)arg1) -> float :
None( (carla.Landmark)arg1) -> float :"""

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

class Lane:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_left_lane(self, *args, **kwargs) -> Lane:
        """get_left_lane( (Lane)arg1) -> Lane :"""

    def get_next_lane(self, *args, **kwargs) -> list[Any]:
        """get_next_lane( (Lane)arg1) -> list :"""

    def get_previous_lane(self, *args, **kwargs) -> list[Any]:
        """get_previous_lane( (Lane)arg1) -> list :"""

    def get_right_lane(self, *args, **kwargs) -> Lane:
        """get_right_lane( (Lane)arg1) -> Lane :"""

    def get_road(self, *args, **kwargs) -> Road:
        """get_road( (Lane)arg1) -> Road :"""

    def get_section(self, *args, **kwargs) -> LaneSection:
        """get_section( (Lane)arg1) -> LaneSection :"""

    def get_transform(self, *args, **kwargs) -> Transform:
        """get_transform( (Lane)arg1, (float)s) -> Transform :"""

    def get_waypoint(self, *args, **kwargs) -> Waypoint:
        """get_waypoint( (Lane)arg1, (float)s) -> Waypoint :"""

    def get_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_waypoints( (Lane)arg1, (float)distance) -> list :"""

    def get_width(self, *args, **kwargs) -> float:
        """get_width( (Lane)arg1, (float)s) -> float :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Lane)arg1, (Lane)arg2) -> bool :"""

    def __hash__(self) -> int:
        """__hash__( (Lane)arg1) -> int :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Lane)arg1, (Lane)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def id(self) -> int:
        """None( (carla.Lane)arg1) -> int :
None( (carla.Lane)arg1) -> int :"""

    @property
    def is_positive_direction(self) -> bool:
        """None( (carla.Lane)arg1) -> bool :
None( (carla.Lane)arg1) -> bool :"""

    @property
    def is_straight(self) -> bool:
        """None( (carla.Lane)arg1) -> bool :
None( (carla.Lane)arg1) -> bool :"""

    @property
    def length(self) -> float:
        """None( (carla.Lane)arg1) -> float :
None( (carla.Lane)arg1) -> float :"""

    @property
    def level(self) -> bool:
        """None( (carla.Lane)arg1) -> bool :
None( (carla.Lane)arg1) -> bool :"""

    @property
    def road_id(self) -> int:
        """None( (carla.Lane)arg1) -> int :
None( (carla.Lane)arg1) -> int :"""

    @property
    def s_start(self) -> float:
        """None( (carla.Lane)arg1) -> float :
None( (carla.Lane)arg1) -> float :"""

    @property
    def section_id(self) -> int:
        """None( (carla.Lane)arg1) -> int :
None( (carla.Lane)arg1) -> int :"""

    @property
    def type(self) -> LaneType:
        """None( (carla.Lane)arg1) -> carla.LaneType :
None( (carla.Lane)arg1) -> carla.LaneType :"""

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
    def actor(self) -> Actor:
        """None( (carla.LaneInvasionEvent)arg1) -> carla.Actor :
None( (carla.LaneInvasionEvent)arg1) -> carla.Actor :"""

    @property
    def crossed_lane_markings(self) -> list[Any]:
        """None( (carla.LaneInvasionEvent)arg1) -> list :
None( (carla.LaneInvasionEvent)arg1) -> list :"""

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
    def color(self) -> LaneMarkingColor:
        """None( (carla.LaneMarking)arg1) -> carla.LaneMarkingColor :
None( (carla.LaneMarking)arg1) -> carla.LaneMarkingColor :"""

    @property
    def lane_change(self) -> LaneChange:
        """None( (carla.LaneMarking)arg1) -> carla.LaneChange :
None( (carla.LaneMarking)arg1) -> carla.LaneChange :"""

    @property
    def type(self) -> LaneMarkingType:
        """None( (carla.LaneMarking)arg1) -> carla.LaneMarkingType :
None( (carla.LaneMarking)arg1) -> carla.LaneMarkingType :"""

    @property
    def width(self) -> float:
        """None( (carla.LaneMarking)arg1) -> float :
None( (carla.LaneMarking)arg1) -> float :"""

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

class LaneSection:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def contains_lane(self, *args, **kwargs) -> bool:
        """contains_lane( (LaneSection)arg1, (GBufferTextureID)lane_id) -> bool :"""

    def get_lane(self, *args, **kwargs) -> Lane:
        """get_lane( (LaneSection)arg1, (GBufferTextureID)lane_id) -> Lane :"""

    def get_lanes(self, *args, **kwargs) -> list[Any]:
        """get_lanes( (LaneSection)arg1 [, (LaneType)lane_type=carla.LaneType.Driving]) -> list :"""

    def get_next_section(self, *args, **kwargs) -> LaneSection:
        """get_next_section( (LaneSection)arg1) -> LaneSection :"""

    def get_previous_section(self, *args, **kwargs) -> LaneSection:
        """get_previous_section( (LaneSection)arg1) -> LaneSection :"""

    def get_road(self, *args, **kwargs) -> Road:
        """get_road( (LaneSection)arg1) -> Road :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (LaneSection)arg1, (LaneSection)arg2) -> bool :"""

    def __hash__(self) -> int:
        """__hash__( (LaneSection)arg1) -> int :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (LaneSection)arg1, (LaneSection)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def id(self) -> int:
        """None( (carla.LaneSection)arg1) -> int :
None( (carla.LaneSection)arg1) -> int :"""

    @property
    def length(self) -> float:
        """None( (carla.LaneSection)arg1) -> float :
None( (carla.LaneSection)arg1) -> float :"""

    @property
    def road_id(self) -> int:
        """None( (carla.LaneSection)arg1) -> int :
None( (carla.LaneSection)arg1) -> int :"""

    @property
    def s_start(self) -> float:
        """None( (carla.LaneSection)arg1) -> float :
None( (carla.LaneSection)arg1) -> float :"""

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
        """__iter__( (LidarMeasurement)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (LidarMeasurement)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (LidarMeasurement)arg1, (int)arg2, (LidarDetection)arg3) -> None :"""

    @property
    def channels(self) -> int:
        """None( (carla.LidarMeasurement)arg1) -> int :
None( (carla.LidarMeasurement)arg1) -> int :"""

    @property
    def horizontal_angle(self) -> float:
        """None( (carla.LidarMeasurement)arg1) -> float :
None( (carla.LidarMeasurement)arg1) -> float :"""

    @property
    def raw_data(self) -> object:
        """None( (carla.LidarMeasurement)arg1) -> object :
None( (carla.LidarMeasurement)arg1) -> object :"""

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
    def color(self) -> Color:
        """None( (carla.Light)arg1) -> carla.Color :
None( (carla.Light)arg1) -> carla.Color :"""

    @property
    def id(self) -> int:
        """None( (carla.Light)arg1) -> int :
None( (carla.Light)arg1) -> int :"""

    @property
    def intensity(self) -> float:
        """None( (carla.Light)arg1) -> float :
None( (carla.Light)arg1) -> float :"""

    @property
    def is_on(self) -> bool:
        """None( (carla.Light)arg1) -> bool :
None( (carla.Light)arg1) -> bool :"""

    @property
    def light_group(self) -> LightGroup:
        """None( (carla.Light)arg1) -> carla.LightGroup :
None( (carla.Light)arg1) -> carla.LightGroup :"""

    @property
    def light_state(self) -> LightState:
        """None( (carla.Light)arg1) -> carla.LightState :
None( (carla.Light)arg1) -> carla.LightState :"""

    @property
    def location(self) -> Location:
        """None( (carla.Light)arg1) -> carla.Location :
None( (carla.Light)arg1) -> carla.Location :"""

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
        """get_all_lights( (LightManager)arg1 [, (LightGroup)light_group=carla.LightGroup.NONE]) -> list :"""

    def get_color(self, *args, **kwargs) -> list[Any]:
        """get_color( (LightManager)arg1, (object)lights) -> list :"""

    def get_intensity(self, *args, **kwargs) -> list[Any]:
        """get_intensity( (LightManager)arg1, (object)lights) -> list :"""

    def get_light_group(self, *args, **kwargs) -> list[Any]:
        """get_light_group( (LightManager)arg1, (object)lights) -> list :"""

    def get_light_state(self, *args, **kwargs) -> list[Any]:
        """get_light_state( (LightManager)arg1, (object)lights) -> list :"""

    def get_turned_off_lights(self, *args, **kwargs) -> list[Any]:
        """get_turned_off_lights( (LightManager)arg1 [, (LightGroup)light_group=carla.LightGroup.NONE]) -> list :"""

    def get_turned_on_lights(self, *args, **kwargs) -> list[Any]:
        """get_turned_on_lights( (LightManager)arg1 [, (LightGroup)light_group=carla.LightGroup.NONE]) -> list :"""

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
__init__( (object)arg1 [, (float)intensity=0.0 [, (Color)color=<carla.Color object at 0x0000022E78DF0190> [, (LightGroup)group=carla.LightGroup.NONE [, (bool)active=False]]]]) -> None :"""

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

    @staticmethod
    def from_right_handed(*args, **kwargs) -> Location:
        """from_right_handed( (RightHandedVector3D)location) -> Location :"""

    def to_right_handed(self, *args, **kwargs) -> RightHandedVector3D:
        """to_right_handed( (Location)arg1) -> RightHandedVector3D :"""

    def __abs__(self) -> Vector3D:
        """__abs__( (Location)arg1) -> Vector3D :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Location)arg1, (Vector3D)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Location)arg1, (Vector3D)arg2) -> bool :"""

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
        """geolocation_to_transform( (Map)arg1, (GeoLocation)geo_location) -> Location :
geolocation_to_transform( (Map)arg1, (GeoLocation)geo_location, (GeoProjectionTM)projection) -> Location :
geolocation_to_transform( (Map)arg1, (GeoLocation)geo_location, (GeoProjectionUTM)projection) -> Location :
geolocation_to_transform( (Map)arg1, (GeoLocation)geo_location, (GeoProjectionWebMerc)projection) -> Location :
geolocation_to_transform( (Map)arg1, (GeoLocation)geo_location, (GeoProjectionLCC2SP)projection) -> Location :"""

    def get_all_landmarks(self, *args, **kwargs) -> list[Any]:
        """get_all_landmarks( (Map)arg1) -> list :"""

    def get_all_landmarks_from_id(self, *args, **kwargs) -> list[Any]:
        """get_all_landmarks_from_id( (Map)arg1, (str)opendrive_id) -> list :"""

    def get_all_landmarks_of_type(self, *args, **kwargs) -> list[Any]:
        """get_all_landmarks_of_type( (Map)arg1, (str)type) -> list :"""

    def get_crosswalks(self, *args, **kwargs) -> list[Any]:
        """get_crosswalks( (Map)arg1) -> list :"""

    def get_geoprojection(self, *args, **kwargs) -> object:
        """get_geoprojection( (Map)arg1) -> object :"""

    def get_georeference(self, *args, **kwargs) -> GeoLocation:
        """get_georeference( (Map)arg1) -> GeoLocation :"""

    def get_junction_by_id(self, *args, **kwargs) -> Junction:
        """get_junction_by_id( (Map)arg1, (GBufferTextureID)junction_id) -> Junction :"""

    def get_junctions(self, *args, **kwargs) -> list[Any]:
        """get_junctions( (Map)arg1) -> list :"""

    def get_landmark_group(self, *args, **kwargs) -> list[Any]:
        """get_landmark_group( (Map)arg1, (Landmark)landmark) -> list :"""

    def get_lane(self, *args, **kwargs) -> Lane:
        """get_lane( (Map)arg1, (int)road_id, (int)section_id, (GBufferTextureID)lane_id) -> Lane :"""

    def get_lane_section(self, *args, **kwargs) -> LaneSection:
        """get_lane_section( (Map)arg1, (int)road_id, (int)section_id) -> LaneSection :"""

    def get_road(self, *args, **kwargs) -> Road:
        """get_road( (Map)arg1, (int)road_id) -> Road :"""

    def get_roads(self, *args, **kwargs) -> list[Any]:
        """get_roads( (Map)arg1) -> list :"""

    def get_spawn_points(self, *args, **kwargs) -> list[Any]:
        """get_spawn_points( (Map)arg1) -> list :"""

    def get_topology(self, *args, **kwargs) -> list[Any]:
        """get_topology( (Map)arg1) -> list :"""

    def get_waypoint(self, *args, **kwargs) -> Waypoint:
        """get_waypoint( (Map)arg1, (Location)location [, (bool)project_to_road=True [, (GBufferTextureID)lane_type=carla.LaneType.Driving]]) -> Waypoint :"""

    def get_waypoint_xodr(self, *args, **kwargs) -> Waypoint:
        """get_waypoint_xodr( (Map)arg1, (int)road_id, (GBufferTextureID)lane_id, (float)s) -> Waypoint :"""

    def save_to_disk(self, *args, **kwargs) -> None:
        """save_to_disk( (Map)arg1 [, (str)path='']) -> None :"""

    def to_opendrive(self, *args, **kwargs) -> str:
        """to_opendrive( (Map)arg1) -> str :"""

    def transform_to_geolocation(self, *args, **kwargs) -> GeoLocation:
        """transform_to_geolocation( (Map)arg1, (Location)location) -> GeoLocation :
transform_to_geolocation( (Map)arg1, (Location)location, (GeoProjectionTM)projection) -> GeoLocation :
transform_to_geolocation( (Map)arg1, (Location)location, (GeoProjectionUTM)projection) -> GeoLocation :
transform_to_geolocation( (Map)arg1, (Location)location, (GeoProjectionWebMerc)projection) -> GeoLocation :
transform_to_geolocation( (Map)arg1, (Location)location, (GeoProjectionLCC2SP)projection) -> GeoLocation :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def name(self) -> str:
        """None( (carla.Map)arg1) -> str :
None( (carla.Map)arg1) -> str :"""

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

    def __and__(self, other) -> Any:
        ...

    def __invert__(self) -> Any:
        ...

    def __or__(self, other) -> Any:
        ...

    def __rand__(self, other) -> Any:
        ...

    def __ror__(self, other) -> Any:
        ...

    def __rxor__(self, other) -> Any:
        ...

    def __xor__(self, other) -> Any:
        ...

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
    def actor(self) -> Actor:
        """None( (carla.ObstacleDetectionEvent)arg1) -> carla.Actor :
None( (carla.ObstacleDetectionEvent)arg1) -> carla.Actor :"""

    @property
    def distance(self) -> float:
        """None( (carla.ObstacleDetectionEvent)arg1) -> float :
None( (carla.ObstacleDetectionEvent)arg1) -> float :"""

    @property
    def other_actor(self) -> Actor:
        """None( (carla.ObstacleDetectionEvent)arg1) -> carla.Actor :
None( (carla.ObstacleDetectionEvent)arg1) -> carla.Actor :"""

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
        """__iter__( (OpticalFlowImage)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (OpticalFlowImage)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (OpticalFlowImage)arg1, (int)arg2, (OpticalFlowPixel)arg3) -> None :"""

    @property
    def fov(self) -> float:
        """None( (carla.OpticalFlowImage)arg1) -> float :
None( (carla.OpticalFlowImage)arg1) -> float :"""

    @property
    def height(self) -> int:
        """None( (carla.OpticalFlowImage)arg1) -> int :
None( (carla.OpticalFlowImage)arg1) -> int :"""

    @property
    def raw_data(self) -> object:
        """None( (carla.OpticalFlowImage)arg1) -> object :
None( (carla.OpticalFlowImage)arg1) -> object :"""

    @property
    def width(self) -> int:
        """None( (carla.OpticalFlowImage)arg1) -> int :
None( (carla.OpticalFlowImage)arg1) -> int :"""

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
        """convert( (str)osm_file [, (Osm2OdrSettings)settings=<carla.Osm2OdrSettings object at 0x0000022E78E046D0>]) -> str :"""

    def __reduce__(self) -> Any:
        ...

class Osm2OdrSettings:
    __instance_size__: ClassVar[int] = ...
    all_junctions_with_traffic_lights: Incomplete
    center_map: Incomplete
    default_lane_width: Incomplete
    default_sidewalk_width: Incomplete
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

class Quaternion:
    __instance_size__: ClassVar[int] = ...
    w: Incomplete
    x: Incomplete
    y: Incomplete
    z: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0.0 [, (float)y=0.0 [, (float)z=0.0 [, (float)w=1.0]]]]) -> None :
__init__( (object)arg1, (Rotation)rotation) -> None :
__init__( (object)arg1, (RightHandedRotation)rotation) -> None :"""

    def conjugate(self, *args, **kwargs) -> Quaternion:
        """conjugate( (Quaternion)arg1) -> Quaternion :"""

    def get_forward_vector(self, *args, **kwargs) -> Vector3D:
        """get_forward_vector( (Quaternion)arg1) -> Vector3D :"""

    def get_right_vector(self, *args, **kwargs) -> Vector3D:
        """get_right_vector( (Quaternion)arg1) -> Vector3D :"""

    def get_up_vector(self, *args, **kwargs) -> Vector3D:
        """get_up_vector( (Quaternion)arg1) -> Vector3D :"""

    def inverse(self, *args, **kwargs) -> Quaternion:
        """inverse( (Quaternion)arg1) -> Quaternion :"""

    def length(self, *args, **kwargs) -> float:
        """length( (Quaternion)arg1) -> float :"""

    def rotator(self, *args, **kwargs) -> Rotation:
        """rotator( (Quaternion)arg1) -> Rotation :"""

    def to_right_handed_rotation(self, *args, **kwargs) -> RightHandedRotation:
        """to_right_handed_rotation( (Quaternion)arg1) -> RightHandedRotation :"""

    def unit_quaternion(self, *args, **kwargs) -> Quaternion:
        """unit_quaternion( (Quaternion)arg1) -> Quaternion :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Quaternion)arg1, (Quaternion)arg2) -> bool :"""

    def __mul__(self, other) -> object:
        """__mul__( (Quaternion)arg1, (Quaternion)arg2) -> object :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Quaternion)arg1, (Quaternion)arg2) -> bool :"""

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
        """__iter__( (RadarMeasurement)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (RadarMeasurement)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (RadarMeasurement)arg1, (int)arg2, (RadarDetection)arg3) -> None :"""

    @property
    def raw_data(self) -> object:
        """None( (carla.RadarMeasurement)arg1) -> object :
None( (carla.RadarMeasurement)arg1) -> object :"""

class RightHandedRotation:
    __instance_size__: ClassVar[int] = ...
    pitch: Incomplete
    roll: Incomplete
    yaw: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)roll=0.0 [, (float)pitch=0.0 [, (float)yaw=0.0]]]) -> None :"""

    def get_quaternion(self, *args, **kwargs) -> Quaternion:
        """get_quaternion( (RightHandedRotation)arg1) -> Quaternion :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (RightHandedRotation)arg1, (RightHandedRotation)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (RightHandedRotation)arg1, (RightHandedRotation)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class RightHandedTransform:
    __instance_size__: ClassVar[int] = ...
    location: Incomplete
    rotation: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (RightHandedVector3D)location=<carla.RightHandedVector3D object at 0x0000022E774D3610> [, (RightHandedRotation)rotation=<carla.RightHandedRotation object at 0x0000022E774D37D0>]]) -> None :"""

    def get_matrix(self, *args, **kwargs) -> list[Any]:
        """get_matrix( (RightHandedTransform)arg1) -> list :"""

    def get_quaternion(self, *args, **kwargs) -> Quaternion:
        """get_quaternion( (RightHandedTransform)arg1) -> Quaternion :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (RightHandedTransform)arg1, (RightHandedTransform)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (RightHandedTransform)arg1, (RightHandedTransform)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class RightHandedVector3D:
    __instance_size__: ClassVar[int] = ...
    x: Incomplete
    y: Incomplete
    z: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0.0 [, (float)y=0.0 [, (float)z=0.0]]]) -> None :"""

    def to_left_handed(self, *args, **kwargs) -> Vector3D:
        """to_left_handed( (RightHandedVector3D)arg1) -> Vector3D :"""

    def __reduce__(self) -> Any:
        ...

class Road:

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_junction(self, *args, **kwargs) -> Junction:
        """get_junction( (Road)arg1) -> Junction :"""

    def get_lane(self, *args, **kwargs) -> Lane:
        """get_lane( (Road)arg1, (int)section_id, (GBufferTextureID)lane_id) -> Lane :"""

    def get_lane_at(self, *args, **kwargs) -> Lane:
        """get_lane_at( (Road)arg1, (float)s, (GBufferTextureID)lane_id) -> Lane :"""

    def get_lanes(self, *args, **kwargs) -> list[Any]:
        """get_lanes( (Road)arg1, (float)s [, (LaneType)lane_type=carla.LaneType.Driving]) -> list :"""

    def get_next_road(self, *args, **kwargs) -> list[Any]:
        """get_next_road( (Road)arg1) -> list :"""

    def get_previous_road(self, *args, **kwargs) -> list[Any]:
        """get_previous_road( (Road)arg1) -> list :"""

    def get_section(self, *args, **kwargs) -> LaneSection:
        """get_section( (Road)arg1, (int)section_id) -> LaneSection :"""

    def get_section_at(self, *args, **kwargs) -> LaneSection:
        """get_section_at( (Road)arg1, (float)s) -> LaneSection :"""

    def get_sections(self, *args, **kwargs) -> list[Any]:
        """get_sections( (Road)arg1) -> list :"""

    def get_transform_at(self, *args, **kwargs) -> Transform:
        """get_transform_at( (Road)arg1, (float)s) -> Transform :"""

    def get_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_waypoints( (Road)arg1, (float)distance [, (LaneType)lane_type=carla.LaneType.Driving]) -> list :"""

    def get_waypoints_at(self, *args, **kwargs) -> list[Any]:
        """get_waypoints_at( (Road)arg1, (float)s [, (LaneType)lane_type=carla.LaneType.Driving]) -> list :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Road)arg1, (Road)arg2) -> bool :"""

    def __hash__(self) -> int:
        """__hash__( (Road)arg1) -> int :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (Road)arg1, (Road)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def id(self) -> int:
        """None( (carla.Road)arg1) -> int :
None( (carla.Road)arg1) -> int :"""

    @property
    def is_junction(self) -> bool:
        """None( (carla.Road)arg1) -> bool :
None( (carla.Road)arg1) -> bool :"""

    @property
    def is_rht(self) -> bool:
        """None( (carla.Road)arg1) -> bool :
None( (carla.Road)arg1) -> bool :"""

    @property
    def junction_id(self) -> int:
        """None( (carla.Road)arg1) -> int :
None( (carla.Road)arg1) -> int :"""

    @property
    def length(self) -> float:
        """None( (carla.Road)arg1) -> float :
None( (carla.Road)arg1) -> float :"""

    @property
    def name(self) -> str:
        """None( (carla.Road)arg1) -> str :
None( (carla.Road)arg1) -> str :"""

    @property
    def predecessor_id(self) -> int:
        """None( (carla.Road)arg1) -> int :
None( (carla.Road)arg1) -> int :"""

    @property
    def successor_id(self) -> int:
        """None( (carla.Road)arg1) -> int :
None( (carla.Road)arg1) -> int :"""

class Rotation:
    __instance_size__: ClassVar[int] = ...
    pitch: Incomplete
    roll: Incomplete
    yaw: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)pitch=0.0 [, (float)yaw=0.0 [, (float)roll=0.0]]]) -> None :"""

    @staticmethod
    def from_right_handed(*args, **kwargs) -> Rotation:
        """from_right_handed( (RightHandedRotation)rotation) -> Rotation :"""

    def get_forward_vector(self, *args, **kwargs) -> Vector3D:
        """get_forward_vector( (Rotation)arg1) -> Vector3D :"""

    def get_normalized(self, *args, **kwargs) -> Rotation:
        """get_normalized( (Rotation)arg1) -> Rotation :"""

    def get_right_vector(self, *args, **kwargs) -> Vector3D:
        """get_right_vector( (Rotation)arg1) -> Vector3D :"""

    def get_up_vector(self, *args, **kwargs) -> Vector3D:
        """get_up_vector( (Rotation)arg1) -> Vector3D :"""

    def to_right_handed(self, *args, **kwargs) -> RightHandedRotation:
        """to_right_handed( (Rotation)arg1) -> RightHandedRotation :"""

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
        """__iter__( (SemanticLidarMeasurement)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (SemanticLidarMeasurement)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (SemanticLidarMeasurement)arg1, (int)arg2, (SemanticLidarDetection)arg3) -> None :"""

    @property
    def channels(self) -> int:
        """None( (carla.SemanticLidarMeasurement)arg1) -> int :
None( (carla.SemanticLidarMeasurement)arg1) -> int :"""

    @property
    def horizontal_angle(self) -> float:
        """None( (carla.SemanticLidarMeasurement)arg1) -> float :
None( (carla.SemanticLidarMeasurement)arg1) -> float :"""

    @property
    def raw_data(self) -> object:
        """None( (carla.SemanticLidarMeasurement)arg1) -> object :
None( (carla.SemanticLidarMeasurement)arg1) -> object :"""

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
    def frame(self) -> int:
        """None( (carla.SensorData)arg1) -> int :
None( (carla.SensorData)arg1) -> int :"""

    @property
    def timestamp(self) -> float:
        """None( (carla.SensorData)arg1) -> float :
None( (carla.SensorData)arg1) -> float :"""

    @property
    def transform(self) -> Transform:
        """None( (carla.SensorData)arg1) -> carla.Transform :
None( (carla.SensorData)arg1) -> carla.Transform :"""

class ServerSideSensor(Sensor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def disable_for_ros(self, *args, **kwargs) -> None:
        """disable_for_ros( (ServerSideSensor)arg1) -> None :"""

    def enable_for_ros(self, *args, **kwargs) -> None:
        """enable_for_ros( (ServerSideSensor)arg1) -> None :"""

    def is_enabled_for_ros(self, *args, **kwargs) -> bool:
        """is_enabled_for_ros( (ServerSideSensor)arg1) -> bool :"""

    def is_listening_gbuffer(self, *args, **kwargs) -> bool:
        """is_listening_gbuffer( (ServerSideSensor)arg1, (int)gbuffer_id) -> bool :"""

    def listen_to_gbuffer(self, *args, **kwargs) -> None:
        """listen_to_gbuffer( (ServerSideSensor)arg1, (int)gbuffer_id, (object)callback) -> None :"""

    def send(self, *args, **kwargs) -> None:
        """send( (ServerSideSensor)arg1, (CustomV2XBytes)message) -> None :"""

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
    def height(self) -> int:
        """None( (carla.TextureColor)arg1) -> int :
None( (carla.TextureColor)arg1) -> int :"""

    @property
    def width(self) -> int:
        """None( (carla.TextureColor)arg1) -> int :
None( (carla.TextureColor)arg1) -> int :"""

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
    def height(self) -> int:
        """None( (carla.TextureFloatColor)arg1) -> int :
None( (carla.TextureFloatColor)arg1) -> int :"""

    @property
    def width(self) -> int:
        """None( (carla.TextureFloatColor)arg1) -> int :
None( (carla.TextureFloatColor)arg1) -> int :"""

class Timestamp:
    __instance_size__: ClassVar[int] = ...
    delta_seconds: Incomplete
    elapsed_seconds: Incomplete
    frame: Incomplete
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

    def get_elapsed_time(self, *args, **kwargs) -> float:
        """get_elapsed_time( (TrafficLight)arg1) -> float :"""

    def get_green_time(self, *args, **kwargs) -> float:
        """get_green_time( (TrafficLight)arg1) -> float :"""

    def get_group_traffic_lights(self, *args, **kwargs) -> list[Any]:
        """get_group_traffic_lights( (TrafficLight)arg1) -> list :"""

    def get_light_boxes(self, *args, **kwargs) -> list[Any]:
        """get_light_boxes( (TrafficLight)arg1) -> list :"""

    def get_pole_index(self, *args, **kwargs) -> int:
        """get_pole_index( (TrafficLight)arg1) -> int :"""

    def get_red_time(self, *args, **kwargs) -> float:
        """get_red_time( (TrafficLight)arg1) -> float :"""

    def get_state(self, *args, **kwargs) -> TrafficLightState:
        """get_state( (TrafficLight)arg1) -> TrafficLightState :"""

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
    def state(self) -> TrafficLightState:
        """None( (carla.TrafficLight)arg1) -> carla.TrafficLightState :
None( (carla.TrafficLight)arg1) -> carla.TrafficLightState :"""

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

    def global_large_vehicle_wide_turn(self, *args, **kwargs) -> None:
        """global_large_vehicle_wide_turn( (TrafficManager)arg1, (bool)enable) -> None :"""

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

    def vehicle_large_vehicle_wide_turn(self, *args, **kwargs) -> None:
        """vehicle_large_vehicle_wide_turn( (TrafficManager)arg1, (Actor)actor, (bool)enable) -> None :"""

    def vehicle_percentage_speed_difference(self, *args, **kwargs) -> None:
        """vehicle_percentage_speed_difference( (TrafficManager)arg1, (Actor)actor, (float)percentage) -> None :"""

    def __reduce__(self) -> Any:
        ...

class TrafficSign(Actor):

    def __init__(self, *args, **kwargs) -> None:
        """Raises an exception
This class cannot be instantiated from Python"""

    def get_affected_lane_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_affected_lane_waypoints( (TrafficSign)arg1) -> list :"""

    def get_opendrive_id(self, *args, **kwargs) -> str:
        """get_opendrive_id( (TrafficSign)arg1) -> str :"""

    def get_stop_waypoints(self, *args, **kwargs) -> list[Any]:
        """get_stop_waypoints( (TrafficSign)arg1) -> list :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def trigger_volume(self) -> BoundingBox:
        """None( (carla.TrafficSign)arg1) -> carla.BoundingBox :
None( (carla.TrafficSign)arg1) -> carla.BoundingBox :"""

class Transform:
    __instance_size__: ClassVar[int] = ...
    location: Incomplete
    rotation: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (Location)location=<carla.Location object at 0x0000022E774D3840> [, (Rotation)rotation=<carla.Rotation object at 0x0000022E774D35A0>]]) -> None :"""

    @staticmethod
    def from_right_handed(*args, **kwargs) -> Transform:
        """from_right_handed( (RightHandedTransform)transform) -> Transform :"""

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

    def to_right_handed(self, *args, **kwargs) -> RightHandedTransform:
        """to_right_handed( (Transform)arg1) -> RightHandedTransform :"""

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
        """make_unit_vector( (Vector2D)arg1 [, (float)epsilon=2.384185791015625e-07]) -> Vector2D :"""

    def squared_length(self, *args, **kwargs) -> float:
        """squared_length( (Vector2D)arg1) -> float :"""

    def __add__(self, other) -> object:
        """__add__( (Vector2D)arg1, (Vector2D)arg2) -> object :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Vector2D)arg1, (Vector2D)arg2) -> bool :"""

    def __iadd__(self, other) -> object:
        """__iadd__( (Vector2D)arg1, (Vector2D)arg2) -> object :"""

    def __idiv__(self, *args, **kwargs) -> object:
        """__idiv__( (Vector2D)arg1, (float)arg2) -> object :"""

    def __imul__(self, other) -> object:
        """__imul__( (Vector2D)arg1, (float)arg2) -> object :"""

    def __isub__(self, other) -> object:
        """__isub__( (Vector2D)arg1, (Vector2D)arg2) -> object :"""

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
        """make_unit_vector( (Vector3D)arg1 [, (float)epsilon=2.384185791015625e-07]) -> Vector3D :"""

    def squared_length(self, *args, **kwargs) -> float:
        """squared_length( (Vector3D)arg1) -> float :"""

    def __abs__(self) -> Vector3D:
        """__abs__( (Vector3D)arg1) -> Vector3D :"""

    def __add__(self, other) -> object:
        """__add__( (Vector3D)arg1, (Vector3D)arg2) -> object :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (Vector3D)arg1, (Vector3D)arg2) -> bool :"""

    def __iadd__(self, other) -> object:
        """__iadd__( (Vector3D)arg1, (Vector3D)arg2) -> object :"""

    def __idiv__(self, *args, **kwargs) -> object:
        """__idiv__( (Vector3D)arg1, (float)arg2) -> object :"""

    def __imul__(self, other) -> object:
        """__imul__( (Vector3D)arg1, (float)arg2) -> object :"""

    def __isub__(self, other) -> object:
        """__isub__( (Vector3D)arg1, (Vector3D)arg2) -> object :"""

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

class VectorOfBones:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (VectorOfBones)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (VectorOfBones)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (VectorOfBones)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (VectorOfBones)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (VectorOfBones)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (VectorOfBones)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (VectorOfBones)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (VectorOfBones)arg1, (object)arg2, (object)arg3) -> None :"""

class VectorOfBonesOut:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (VectorOfBonesOut)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (VectorOfBonesOut)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (VectorOfBonesOut)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (VectorOfBonesOut)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (VectorOfBonesOut)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (VectorOfBonesOut)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (VectorOfBonesOut)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (VectorOfBonesOut)arg1, (object)arg2, (object)arg3) -> None :"""

class VectorOfInts:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (VectorOfInts)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (VectorOfInts)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (VectorOfInts)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (VectorOfInts)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (VectorOfInts)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (VectorOfInts)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (VectorOfInts)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (VectorOfInts)arg1, (object)arg2, (object)arg3) -> None :"""

class VectorOfTransform:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (VectorOfTransform)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (VectorOfTransform)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (VectorOfTransform)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (VectorOfTransform)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (VectorOfTransform)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (VectorOfTransform)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (VectorOfTransform)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (VectorOfTransform)arg1, (object)arg2, (object)arg3) -> None :"""

class VectorOfVector2D:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (VectorOfVector2D)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (VectorOfVector2D)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (VectorOfVector2D)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (VectorOfVector2D)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (VectorOfVector2D)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (VectorOfVector2D)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (VectorOfVector2D)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (VectorOfVector2D)arg1, (object)arg2, (object)arg3) -> None :"""

class VectorOfWheels:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (VectorOfWheels)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (VectorOfWheels)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (VectorOfWheels)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (VectorOfWheels)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (VectorOfWheels)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (VectorOfWheels)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (VectorOfWheels)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (VectorOfWheels)arg1, (object)arg2, (object)arg3) -> None :"""

class VectorOfWheelsTelemetry:
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def append(self, *args, **kwargs) -> None:
        """append( (VectorOfWheelsTelemetry)arg1, (object)arg2) -> None :"""

    def extend(self, *args, **kwargs) -> None:
        """extend( (VectorOfWheelsTelemetry)arg1, (object)arg2) -> None :"""

    def __contains__(self, other) -> bool:
        """__contains__( (VectorOfWheelsTelemetry)arg1, (object)arg2) -> bool :"""

    def __delitem__(self, other) -> None:
        """__delitem__( (VectorOfWheelsTelemetry)arg1, (object)arg2) -> None :"""

    def __getitem__(self, index) -> object:
        """__getitem__( (VectorOfWheelsTelemetry)arg1, (object)arg2) -> object :"""

    def __iter__(self) -> object:
        """__iter__( (VectorOfWheelsTelemetry)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (VectorOfWheelsTelemetry)arg1) -> int :"""

    def __reduce__(self) -> Any:
        ...

    def __setitem__(self, index, object) -> None:
        """__setitem__( (VectorOfWheelsTelemetry)arg1, (object)arg2, (object)arg3) -> None :"""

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
        """enable_chrono_physics( (Vehicle)arg1 [, (int)max_substeps=30 [, (float)max_substep_delta_time=0.002 [, (str)vehicle_json='' [, (str)powertrain_json='' [, (str)tire_json='' [, (str)base_json_path='']]]]]]) -> None :"""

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

    def get_vehicle_bone_world_transforms(self, *args, **kwargs) -> list[Any]:
        """get_vehicle_bone_world_transforms( (Vehicle)arg1) -> list :"""

    def get_wheel_pitch_angle(self, *args, **kwargs) -> float:
        """get_wheel_pitch_angle( (Vehicle)arg1, (VehicleWheelLocation)wheel_location) -> float :"""

    def get_wheel_steer_angle(self, *args, **kwargs) -> float:
        """get_wheel_steer_angle( (Vehicle)arg1, (VehicleWheelLocation)wheel_location) -> float :"""

    def get_wheel_suspension_offset(self, *args, **kwargs) -> float:
        """get_wheel_suspension_offset( (Vehicle)arg1, (VehicleWheelLocation)wheel_location) -> float :"""

    def is_at_traffic_light(self, *args, **kwargs) -> bool:
        """is_at_traffic_light( (Vehicle)arg1) -> bool :"""

    def is_door_open(self, *args, **kwargs) -> bool:
        """is_door_open( (Vehicle)arg1, (VehicleDoor)door_idx) -> bool :"""

    def open_door(self, *args, **kwargs) -> None:
        """open_door( (Vehicle)arg1, (VehicleDoor)door_idx) -> None :"""

    def set_autopilot(self, *args, **kwargs) -> None:
        """set_autopilot( (Vehicle)arg1 [, (bool)enabled=True [, (int)tm_port=8000]]) -> None :"""

    def set_light_state(self, *args, **kwargs) -> None:
        """set_light_state( (Vehicle)arg1, (VehicleLightState)light_state) -> None :"""

    def set_wheel_animation_override(self, *args, **kwargs) -> None:
        """set_wheel_animation_override( (Vehicle)arg1, (bool)enabled) -> None :"""

    def set_wheel_pitch_angle(self, *args, **kwargs) -> None:
        """set_wheel_pitch_angle( (Vehicle)arg1, (VehicleWheelLocation)arg2, (float)wheel_location) -> None :"""

    def set_wheel_steer_direction(self, *args, **kwargs) -> None:
        """set_wheel_steer_direction( (Vehicle)arg1, (VehicleWheelLocation)arg2, (float)wheel_location) -> None :"""

    def set_wheel_suspension_offset(self, *args, **kwargs) -> None:
        """set_wheel_suspension_offset( (Vehicle)arg1, (VehicleWheelLocation)arg2, (float)wheel_location) -> None :"""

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
    Hood: ClassVar[VehicleDoor] = ...
    RL: ClassVar[VehicleDoor] = ...
    RR: ClassVar[VehicleDoor] = ...
    Trunk: ClassVar[VehicleDoor] = ...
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
    brake_effect: Incomplete
    center_of_mass: Incomplete
    change_down_rpm: Incomplete
    change_up_rpm: Incomplete
    chassis_height: Incomplete
    chassis_width: Incomplete
    differential_type: Incomplete
    downforce_coefficient: Incomplete
    drag_area: Incomplete
    drag_coefficient: Incomplete
    final_ratio: Incomplete
    forward_gear_ratios: Incomplete
    front_rear_split: Incomplete
    gear_change_time: Incomplete
    idle_rpm: Incomplete
    inertia_tensor_scale: Incomplete
    mass: Incomplete
    max_rpm: Incomplete
    max_torque: Incomplete
    rev_down_rate: Incomplete
    rev_up_moi: Incomplete
    reverse_gear_ratios: Incomplete
    sleep_slope_limit: Incomplete
    sleep_threshold: Incomplete
    steering_curve: Incomplete
    torque_curve: Incomplete
    transmission_efficiency: Incomplete
    use_automatic_gears: Incomplete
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
    __instance_size__: ClassVar[int] = ...
    brake: Incomplete
    engine_rpm: Incomplete
    gear: Incomplete
    speed: Incomplete
    steer: Incomplete
    throttle: Incomplete
    wheels: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1) -> None :"""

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

class Velocity(Vector3D):
    __instance_size__: ClassVar[int] = ...

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)x=0.0 [, (float)y=0.0 [, (float)z=0.0]]]) -> None :
__init__( (object)arg1, (Vector3D)rhs) -> None :"""

    def __reduce__(self) -> Any:
        ...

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
    def bone_transforms(self) -> list[Any]:
        """None( (carla.WalkerBoneControlOut)arg1) -> list :
None( (carla.WalkerBoneControlOut)arg1) -> list :"""

class WalkerControl:
    __instance_size__: ClassVar[int] = ...
    direction: Incomplete
    jump: Incomplete
    speed: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (Vector3D)direction=<carla.Vector3D object at 0x0000022E774D3920> [, (float)speed=0.0 [, (bool)jump=False]]]) -> None :"""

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

    def get_lane(self, *args, **kwargs) -> Lane:
        """get_lane( (Waypoint)arg1) -> Lane :"""

    def get_left_lane(self, *args, **kwargs) -> Waypoint:
        """get_left_lane( (Waypoint)arg1) -> Waypoint :"""

    def get_left_waypoint(self, *args, **kwargs) -> Waypoint:
        """get_left_waypoint( (Waypoint)arg1) -> Waypoint :"""

    def get_right_lane(self, *args, **kwargs) -> Waypoint:
        """get_right_lane( (Waypoint)arg1) -> Waypoint :"""

    def get_right_waypoint(self, *args, **kwargs) -> Waypoint:
        """get_right_waypoint( (Waypoint)arg1) -> Waypoint :"""

    def get_road(self, *args, **kwargs) -> Road:
        """get_road( (Waypoint)arg1) -> Road :"""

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
    def id(self) -> int:
        """None( (carla.Waypoint)arg1) -> int :
None( (carla.Waypoint)arg1) -> int :"""

    @property
    def is_junction(self) -> bool:
        """None( (carla.Waypoint)arg1) -> bool :
None( (carla.Waypoint)arg1) -> bool :"""

    @property
    def is_rht(self) -> bool:
        """None( (carla.Waypoint)arg1) -> bool :
None( (carla.Waypoint)arg1) -> bool :"""

    @property
    def junction_id(self) -> int:
        """None( (carla.Waypoint)arg1) -> int :
None( (carla.Waypoint)arg1) -> int :"""

    @property
    def lane_change(self) -> LaneChange:
        """None( (carla.Waypoint)arg1) -> carla.LaneChange :
None( (carla.Waypoint)arg1) -> carla.LaneChange :"""

    @property
    def lane_id(self) -> int:
        """None( (carla.Waypoint)arg1) -> int :
None( (carla.Waypoint)arg1) -> int :"""

    @property
    def lane_type(self) -> LaneType:
        """None( (carla.Waypoint)arg1) -> carla.LaneType :
None( (carla.Waypoint)arg1) -> carla.LaneType :"""

    @property
    def lane_width(self) -> float:
        """None( (carla.Waypoint)arg1) -> float :
None( (carla.Waypoint)arg1) -> float :"""

    @property
    def left_lane_marking(self) -> object:
        """None( (carla.Waypoint)arg1) -> object :
None( (carla.Waypoint)arg1) -> object :"""

    @property
    def right_lane_marking(self) -> object:
        """None( (carla.Waypoint)arg1) -> object :
None( (carla.Waypoint)arg1) -> object :"""

    @property
    def road_id(self) -> int:
        """None( (carla.Waypoint)arg1) -> int :
None( (carla.Waypoint)arg1) -> int :"""

    @property
    def s(self) -> float:
        """None( (carla.Waypoint)arg1) -> float :
None( (carla.Waypoint)arg1) -> float :"""

    @property
    def section_id(self) -> int:
        """None( (carla.Waypoint)arg1) -> int :
None( (carla.Waypoint)arg1) -> int :"""

    @property
    def transform(self) -> Transform:
        """None( (carla.Waypoint)arg1) -> carla.Transform :
None( (carla.Waypoint)arg1) -> carla.Transform :"""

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
    abs_enabled: Incomplete
    affected_by_brake: Incomplete
    affected_by_engine: Incomplete
    affected_by_handbrake: Incomplete
    affected_by_steering: Incomplete
    axle_type: Incomplete
    cornering_stiffness: Incomplete
    external_torque_combine_method: Incomplete
    friction_force_multiplier: Incomplete
    lateral_slip_graph: Incomplete
    location: Incomplete
    max_brake_torque: Incomplete
    max_hand_brake_torque: Incomplete
    max_steer_angle: Incomplete
    max_wheelspin_rotation: Incomplete
    offset: Incomplete
    old_location: Incomplete
    rollbar_scaling: Incomplete
    side_slip_modifier: Incomplete
    skid_threshold: Incomplete
    slip_threshold: Incomplete
    spring_preload: Incomplete
    spring_rate: Incomplete
    suspension_axis: Incomplete
    suspension_damping_ratio: Incomplete
    suspension_force_offset: Incomplete
    suspension_max_drop: Incomplete
    suspension_max_raise: Incomplete
    suspension_smoothing: Incomplete
    sweep_shape: Incomplete
    sweep_type: Incomplete
    traction_control_enabled: Incomplete
    velocity: Incomplete
    wheel_index: Incomplete
    wheel_load_ratio: Incomplete
    wheel_mass: Incomplete
    wheel_radius: Incomplete
    wheel_width: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :"""

    def __eq__(self, other: object) -> bool:
        """__eq__( (WheelPhysicsControl)arg1, (WheelPhysicsControl)arg2) -> bool :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (WheelPhysicsControl)arg1, (WheelPhysicsControl)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

class WheelTelemetryData:
    __instance_size__: ClassVar[int] = ...
    lat_slip: Incomplete
    long_slip: Incomplete
    omega: Incomplete

    def __init__(self, *args, **kwargs) -> None:
        """__init__( (object)arg1) -> None :
__init__( (object)arg1 [, (float)lat_slip=0.0 [, (float)long_slip=0.0 [, (float)omega=0.0]]]) -> None :"""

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

    def clear_sky_light_map(self, *args, **kwargs) -> None:
        """clear_sky_light_map( (World)arg1) -> None :"""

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

    def get_ego_spawn_points(self, *args, **kwargs) -> list[Any]:
        """get_ego_spawn_points( (World)arg1) -> list :"""

    def get_environment_objects(self, *args, **kwargs) -> list[Any]:
        """get_environment_objects( (World)arg1 [, (int)object_type=carla.CityObjectLabel.Any]) -> list :"""

    def get_imu_sensor_gravity(self, *args, **kwargs) -> float:
        """get_imu_sensor_gravity( (World)arg1) -> float :"""

    def get_level_bbs(self, *args, **kwargs) -> list[Any]:
        """get_level_bbs( (World)arg1 [, (int)bb_type=carla.CityObjectLabel.Any]) -> list :"""

    def get_lightmanager(self, *args, **kwargs) -> LightManager:
        """get_lightmanager( (World)arg1) -> LightManager :"""

    def get_map(self, *args, **kwargs) -> Map:
        """get_map( (World)arg1) -> Map :"""

    def get_names_of_all_objects(self, *args, **kwargs) -> list[Any]:
        """get_names_of_all_objects( (World)arg1) -> list :"""

    def get_publish_tf(self, *args, **kwargs) -> bool:
        """get_publish_tf( (World)arg1) -> bool :"""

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

    def has_sky_light_map(self, *args, **kwargs) -> bool:
        """has_sky_light_map( (World)arg1) -> bool :"""

    def is_weather_enabled(self, *args, **kwargs) -> bool:
        """is_weather_enabled( (World)arg1) -> bool :"""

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

    def set_imu_sensor_gravity(self, *args, **kwargs) -> None:
        """set_imu_sensor_gravity( (World)arg1, (float)gravity) -> None :"""

    def set_pedestrians_cross_factor(self, *args, **kwargs) -> None:
        """set_pedestrians_cross_factor( (World)arg1, (float)percentage) -> None :"""

    def set_pedestrians_seed(self, *args, **kwargs) -> None:
        """set_pedestrians_seed( (World)arg1, (int)seed) -> None :"""

    def set_publish_tf(self, *args, **kwargs) -> None:
        """set_publish_tf( (World)arg1, (bool)publish_tf) -> None :"""

    def set_sky_light_map(self, *args, **kwargs) -> None:
        """set_sky_light_map( (World)arg1, (int)width, (int)height, (object)pixels [, (float)intensity=1.0 [, (GBufferTextureID)face_size=512]]) -> None :
set_sky_light_map( (World)arg1, (TextureFloatColor)panorama [, (float)intensity=1.0 [, (GBufferTextureID)face_size=512]]) -> None :"""

    def set_weather(self, *args, **kwargs) -> None:
        """set_weather( (World)arg1, (WeatherParameters)arg2) -> None :"""

    def spawn_actor(self, *args, **kwargs) -> Actor:
        """spawn_actor( (World)arg1, (ActorBlueprint)blueprint, (Transform)transform [, (Actor)attach_to=None [, (AttachmentType)attachment_type=carla.AttachmentType.Rigid]]) -> Actor :"""

    def spawn_custom_mesh(self, *args, **kwargs) -> None:
        """spawn_custom_mesh( (World)arg1, (object)vertices, (object)triangles [, (str)material='grass']) -> None :"""

    def tick(self, *args, **kwargs) -> int:
        """tick( (World)arg1 [, (float)seconds=0.0]) -> int :"""

    def try_spawn_actor(self, *args, **kwargs) -> Actor:
        """try_spawn_actor( (World)arg1, (ActorBlueprint)blueprint, (Transform)transform [, (Actor)attach_to=None [, (AttachmentType)attachment_type=carla.AttachmentType.Rigid]]) -> Actor :"""

    def unload_map_layer(self, *args, **kwargs) -> None:
        """unload_map_layer( (World)arg1, (MapLayer)map_layers) -> None :"""

    def wait_for_tick(self, *args, **kwargs) -> WorldSnapshot:
        """wait_for_tick( (World)arg1 [, (float)seconds=0.0]) -> WorldSnapshot :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def debug(self) -> Any:
        """None( (carla.World)arg1) -> object :
None( (carla.World)arg1) -> carla.DebugHelper :"""

    @property
    def id(self) -> int:
        """None( (carla.World)arg1) -> int :
None( (carla.World)arg1) -> int :"""

class WorldSettings:
    __instance_size__: ClassVar[int] = ...
    actor_active_distance: Incomplete
    adjust_signs_height_to_ground: Incomplete
    deterministic_collisions: Incomplete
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
__init__( (object)arg1 [, (bool)synchronous_mode=False [, (bool)no_rendering_mode=False [, (float)fixed_delta_seconds=0.0 [, (bool)substepping=True [, (float)max_substep_delta_time=0.01 [, (GBufferTextureID)max_substeps=10 [, (float)max_culling_distance=0.0 [, (bool)deterministic_ragdolls=False [, (float)tile_stream_distance=3000.0 [, (float)actor_active_distance=2000.0 [, (bool)spectator_as_ego=True [, (bool)adjust_signs_height_to_ground=False [, (bool)deterministic_collisions=False]]]]]]]]]]]]]) -> None :"""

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
        """__iter__( (WorldSnapshot)arg1) -> object :"""

    def __len__(self) -> int:
        """__len__( (WorldSnapshot)arg1) -> int :"""

    def __ne__(self, other: object) -> bool:
        """__ne__( (WorldSnapshot)arg1, (WorldSnapshot)arg2) -> bool :"""

    def __reduce__(self) -> Any:
        ...

    @property
    def delta_seconds(self) -> float:
        """None( (carla.WorldSnapshot)arg1) -> float :
None( (carla.WorldSnapshot)arg1) -> float :"""

    @property
    def elapsed_seconds(self) -> float:
        """None( (carla.WorldSnapshot)arg1) -> float :
None( (carla.WorldSnapshot)arg1) -> float :"""

    @property
    def frame(self) -> int:
        """None( (carla.WorldSnapshot)arg1) -> int :
None( (carla.WorldSnapshot)arg1) -> int :"""

    @property
    def frame_count(self) -> int:
        """None( (carla.WorldSnapshot)arg1) -> int :
None( (carla.WorldSnapshot)arg1) -> int :"""

    @property
    def id(self) -> int:
        """None( (carla.WorldSnapshot)arg1) -> int :
None( (carla.WorldSnapshot)arg1) -> int :"""

    @property
    def platform_timestamp(self) -> float:
        """None( (carla.WorldSnapshot)arg1) -> float :
None( (carla.WorldSnapshot)arg1) -> float :"""

    @property
    def timestamp(self) -> Any:
        """None( (carla.WorldSnapshot)arg1) -> object :
None( (carla.WorldSnapshot)arg1) -> carla.Timestamp :"""
