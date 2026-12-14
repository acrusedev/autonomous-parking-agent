"""Local-frame geometry for straight right-side parallel-parking lanes."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True, slots=True)
class ParkingLane:
    """Straight parking strip parameterized in its own local ``(s, l)`` frame.

    Local coordinates follow CARLA's left-handed Z-up convention:
    - ``s`` runs along the driving/parking direction (``yaw_degrees``), from
      ``0.0`` to ``length_m``.
    - ``l`` runs perpendicular to the right of ``s``, centered on the parking
      bay axis (``-width_m / 2`` is the road edge, ``+width_m / 2`` is the
      curb edge).
    - ``approach_lateral_offset_m`` is typically negative so ego approaches on
      the driving lane to the left of the parking strip (parking on its right).
    """

    name: str
    map_name: str
    origin_x: float
    origin_y: float
    origin_z: float
    length_m: float
    width_m: float
    yaw_degrees: float
    approach_lateral_offset_m: float = -4.5
    approach_start_s: float = -8.0

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("ParkingLane name must not be empty")
        if not self.map_name.strip():
            raise ValueError("ParkingLane map_name must not be empty")
        finite_values = (
            self.origin_x,
            self.origin_y,
            self.origin_z,
            self.length_m,
            self.width_m,
            self.yaw_degrees,
            self.approach_lateral_offset_m,
            self.approach_start_s,
        )
        if not all(math.isfinite(value) for value in finite_values):
            raise ValueError("ParkingLane geometry values must be finite")
        if self.length_m <= 0.0:
            raise ValueError("ParkingLane length_m must be positive")
        if self.width_m <= 0.0:
            raise ValueError("ParkingLane width_m must be positive")

    def forward_xy(self) -> tuple[float, float]:
        """Unit vector pointing along ``+s`` in world XY coordinates."""
        radians = math.radians(self.yaw_degrees)
        return math.cos(radians), math.sin(radians)

    def right_xy(self) -> tuple[float, float]:
        """Unit vector pointing along ``+l`` (right of ``+s``) in CARLA XY."""
        radians = math.radians(self.yaw_degrees)
        return -math.sin(radians), math.cos(radians)

    def to_world_xy(self, s: float, l: float) -> tuple[float, float]:
        """Map local ``(s, l)`` coordinates to world ``(x, y)``."""
        fx, fy = self.forward_xy()
        rx, ry = self.right_xy()
        return (
            self.origin_x + s * fx + l * rx,
            self.origin_y + s * fy + l * ry,
        )

    def to_local_xy(self, x: float, y: float) -> tuple[float, float]:
        """Project world ``(x, y)`` coordinates into local ``(s, l)``."""
        dx = x - self.origin_x
        dy = y - self.origin_y
        fx, fy = self.forward_xy()
        rx, ry = self.right_xy()
        return (
            dx * fx + dy * fy,
            dx * rx + dy * ry,
        )

    def gap_local_bounds(
        self,
        *,
        gap_center_s: float,
        gap_length_m: float,
        margin_m: float,
    ) -> tuple[float, float, float, float]:
        """Return ``(s_min, s_max, l_min, l_max)`` for the evaluation box."""
        if gap_length_m <= 0.0:
            raise ValueError("gap_length_m must be positive")
        if margin_m < 0.0:
            raise ValueError("margin_m must be non-negative")
        half_gap = gap_length_m / 2.0
        half_width = self.width_m / 2.0
        return (
            gap_center_s - half_gap + margin_m,
            gap_center_s + half_gap - margin_m,
            -half_width + margin_m,
            half_width - margin_m,
        )

    def select_approach_s(
        self,
        *,
        gap_center_s: float,
        approach_distance_m: float,
    ) -> float:
        """Compute ego start ``s`` behind the gap without leaving the street."""
        return max(self.approach_start_s, gap_center_s - approach_distance_m)


# Legacy full-length street kept for reproducible evaluation of older single-lane
# checkpoints. Its 1.35 deg bend around y=0 causes up to 35 cm curb intrusion;
# training uses the two straight halves (town05_east_south / town05_east_north).
DEFAULT_TOWN05_LANE = ParkingLane(
    name="town05_east_main",
    map_name="Town05_Opt",
    origin_x=185.5,
    origin_y=-94.0,
    origin_z=0.0,
    length_m=188.0,
    width_m=3.0,
    yaw_degrees=90.0,
    approach_lateral_offset_m=-4.5,
    approach_start_s=-8.0,
)

# Verified live in CARLA 1.0 via world.cast_ray() (0.000 m bay height jump and
# curb/obstacle clearance >= 1.96 m from bay axis across the entire length).
_REGISTERED_LANES: tuple[ParkingLane, ...] = (
    DEFAULT_TOWN05_LANE,
    ParkingLane(
        name="town05_east_south",
        map_name="Town05_Opt",
        origin_x=185.21,
        origin_y=-99.23,
        origin_z=0.0,
        length_m=85.0,
        width_m=3.5,
        yaw_degrees=89.33,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town05_east_north",
        map_name="Town05_Opt",
        origin_x=186.54,
        origin_y=14.01,
        origin_z=0.0,
        length_m=83.0,
        width_m=3.5,
        yaw_degrees=90.66,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town05_east_southbound",
        map_name="Town05_Opt",
        origin_x=214.24,
        origin_y=-11.31,
        origin_z=0.0,
        length_m=88.0,
        width_m=3.5,
        yaw_degrees=-90.68,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town05_downtown_south",
        map_name="Town05_Opt",
        origin_x=-134.91,
        origin_y=-76.93,
        origin_z=0.0,
        length_m=48.0,
        width_m=3.0,
        yaw_degrees=90.39,
        approach_lateral_offset_m=-3.25,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town05_downtown_north",
        map_name="Town05_Opt",
        origin_x=-117.30,
        origin_y=75.83,
        origin_z=0.0,
        length_m=46.0,
        width_m=3.0,
        yaw_degrees=-90.51,
        approach_lateral_offset_m=-3.25,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town05_south_eastbound",
        map_name="Town05_Opt",
        origin_x=-35.25,
        origin_y=-84.45,
        origin_z=0.0,
        length_m=52.0,
        width_m=3.5,
        yaw_degrees=0.09,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town05_west_south",
        map_name="Town05_Opt",
        origin_x=-251.34,
        origin_y=-98.90,
        origin_z=10.0,
        length_m=96.0,
        width_m=3.5,
        yaw_degrees=89.17,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town05_west_north",
        map_name="Town05_Opt",
        origin_x=-249.91,
        origin_y=5.94,
        origin_z=10.0,
        length_m=94.0,
        width_m=3.5,
        yaw_degrees=90.80,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    # Held-out Town05_Opt validation street (excluded from town05_train preset).
    ParkingLane(
        name="town05_north_westbound",
        map_name="Town05_Opt",
        origin_x=17.33,
        origin_y=84.59,
        origin_z=0.0,
        length_m=50.0,
        width_m=3.5,
        yaw_degrees=-179.93,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    # Zero-shot generalization test streets on Town03_Opt.
    ParkingLane(
        name="town03_north_parking",
        map_name="Town03_Opt",
        origin_x=21.29,
        origin_y=137.79,
        origin_z=0.0,
        length_m=86.0,
        width_m=3.0,
        yaw_degrees=-0.82,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town03_west_parking",
        map_name="Town03_Opt",
        origin_x=-142.0,
        origin_y=-10.76,
        origin_z=0.0,
        length_m=50.0,
        width_m=3.0,
        yaw_degrees=-89.97,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
    ParkingLane(
        name="town03_east_parking",
        map_name="Town03_Opt",
        origin_x=220.37,
        origin_y=-8.69,
        origin_z=0.0,
        length_m=50.0,
        width_m=3.0,
        yaw_degrees=-179.14,
        approach_lateral_offset_m=-3.5,
        approach_start_s=0.0,
    ),
)

BUILTIN_LANES: dict[str, ParkingLane] = {
    lane.name: lane for lane in _REGISTERED_LANES
}

LANE_PRESETS: dict[str, tuple[str, ...]] = {
    "town05_train": (
        "town05_east_south",
        "town05_east_north",
        "town05_east_southbound",
        "town05_downtown_south",
        "town05_downtown_north",
        "town05_south_eastbound",
        "town05_west_south",
        "town05_west_north",
    ),
    "town05_val": ("town05_north_westbound",),
    "town03_test": (
        "town03_north_parking",
        "town03_west_parking",
        "town03_east_parking",
    ),
}

DEFAULT_TRAIN_PRESETS: dict[str, str] = {
    "Town05_Opt": "town05_train",
}


def lanes_for_map(map_name: str) -> tuple[ParkingLane, ...]:
    """Return all built-in lanes defined for ``map_name``."""
    return tuple(
        lane for lane in BUILTIN_LANES.values() if lane.map_name == map_name
    )


def resolve_train_lanes(
    *,
    map_name: str,
    lane_names: str | None = None,
) -> tuple[ParkingLane, ...]:
    """Resolve training lanes, defaulting to the map's train split if defined."""
    if lane_names is None:
        preset = DEFAULT_TRAIN_PRESETS.get(map_name)
        return resolve_lanes(map_name=map_name, lane_names=preset)
    return resolve_lanes(map_name=map_name, lane_names=lane_names)


def resolve_lanes(
    *,
    map_name: str,
    lane_names: str | None = None,
) -> tuple[ParkingLane, ...]:
    """Resolve CLI lane selection (``None`` / ``'all'``, preset, or comma-separated names)."""
    if lane_names is None or lane_names.strip().lower() == "all":
        available = lanes_for_map(map_name)
        if not available:
            raise ValueError(
                f"No built-in parking lanes registered for map {map_name!r}"
            )
        return available

    tokens = [name.strip() for name in lane_names.split(",") if name.strip()]
    if not tokens:
        raise ValueError("lane_names must not be empty")
    expanded: list[str] = []
    for token in tokens:
        preset = LANE_PRESETS.get(token)
        if preset is not None:
            expanded.extend(preset)
        else:
            expanded.append(token)

    resolved: list[ParkingLane] = []
    for name in expanded:
        lane = BUILTIN_LANES.get(name)
        if lane is None:
            known = ", ".join(sorted((*BUILTIN_LANES, *LANE_PRESETS)))
            raise ValueError(
                f"Unknown parking lane {name!r}; available lanes/presets: {known}"
            )
        if lane.map_name != map_name:
            raise ValueError(
                f"Parking lane {name!r} belongs to map {lane.map_name!r}, "
                f"not {map_name!r}"
            )
        if lane not in resolved:
            resolved.append(lane)
    return tuple(resolved)
