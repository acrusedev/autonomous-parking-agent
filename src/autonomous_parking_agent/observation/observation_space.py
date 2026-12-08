"""Build sensor features for the Gymnasium observation."""

import carla
import numpy as np
from gymnasium.spaces import Box

from ..parking_sensors import PARKING_DIRECTIONS

LIDAR_SECTORS = 72
LIDAR_RANGE_M = 15.0
LIDAR_HEIGHT_M = 3.0
GROUND_TOLERANCE_M = 0.08
LIDAR_HEIGHT_EDGES_M = np.array(
    (GROUND_TOLERANCE_M, 0.30, 0.80, 1.50, 2.50), dtype=np.float32
)
LIDAR_HEIGHT_BANDS = len(LIDAR_HEIGHT_EDGES_M) - 1


def lidar_filter_geometry(
    ego: carla.Vehicle,
) -> tuple[float, tuple[float, float, float, float]]:
    """Return the flat-road height and ego footprint in LiDAR coordinates."""
    corners = ego.bounding_box.get_world_vertices(carla.Transform())
    lidar_height = max(corner.z for corner in corners) + 0.2
    return -lidar_height, (
        min(corner.x for corner in corners),
        max(corner.x for corner in corners),
        min(corner.y for corner in corners),
        max(corner.y for corner in corners),
    )


def lidar_sectors(
    raw_data: bytes,
    *,
    ground_z: float,
    sector_count: int = LIDAR_SECTORS,
    range_m: float = LIDAR_RANGE_M,
    ground_tolerance: float = GROUND_TOLERANCE_M,
    ego_bounds: tuple[float, float, float, float] | None = None,
) -> np.ndarray:
    """Convert XYZI data into a height-band by angular-sector distance grid.

    Sector zero faces forward. Sector indices increase clockwise in CARLA's
    sensor coordinates, where positive Y points to the right. Rows represent
    ground-relative height bands defined by ``LIDAR_HEIGHT_EDGES_M``. Every
    cell stores the nearest horizontal distance normalized by ``range_m``;
    ``1.0`` means that no relevant return was observed in that cell.
    """
    if len(raw_data) % 16:
        raise ValueError("LiDAR raw_data must contain complete XYZI float32 points")
    if sector_count <= 0 or range_m <= 0 or ground_tolerance < 0:
        raise ValueError("Invalid LiDAR sector configuration")

    result = np.ones((LIDAR_HEIGHT_BANDS, sector_count), dtype=np.float32)
    points = np.frombuffer(raw_data, dtype="<f4").reshape(-1, 4)
    if points.size == 0:
        return result

    x, y, z, _ = points.T
    distance = np.hypot(x, y)
    finite = np.isfinite(points).all(axis=1)
    height = z - ground_z
    height_edges = LIDAR_HEIGHT_EDGES_M.copy()
    height_edges[0] = ground_tolerance
    height_band = np.searchsorted(height_edges, height, side="right") - 1
    relevant_height = (height_band >= 0) & (height_band < LIDAR_HEIGHT_BANDS)
    outside_ego = np.ones(len(points), dtype=bool)
    if ego_bounds is not None:
        min_x, max_x, min_y, max_y = ego_bounds
        outside_ego = ~(
            (x >= min_x) & (x <= max_x) & (y >= min_y) & (y <= max_y)
        )
    keep = (
        finite
        & relevant_height
        & outside_ego
        & (distance > 0.0)
        & (distance <= range_m)
        & (z <= LIDAR_HEIGHT_M)
    )
    if not np.any(keep):
        return result

    sector_width = 2 * np.pi / sector_count
    angles = np.mod(np.arctan2(y[keep], x[keep]) + sector_width / 2, 2 * np.pi)
    sectors = (
        np.floor(angles / sector_width).astype(np.intp) % sector_count
    )
    bands = height_band[keep].astype(np.intp)
    normalized_distance = (distance[keep] / range_m).astype(np.float32)
    np.minimum.at(result, (bands, sectors), normalized_distance)
    return result


class ObservationSpace:
    """
    Observation space domain for Gymnasium
    """
    parking_space = Box(0.0, 1.0, shape=(len(PARKING_DIRECTIONS),), dtype=np.float32)
    lidar_space = Box(
        0.0,
        1.0,
        shape=(LIDAR_HEIGHT_BANDS, LIDAR_SECTORS),
        dtype=np.float32,
    )

    def __init__(
            self,
            distances: tuple[float, ...],
            lidar_data: carla.LidarMeasurement,
            ego
        ):
        self._parking = np.asarray(distances, dtype=np.float32)
        if not self.parking_space.contains(self._parking):
            raise ValueError("Expected eight normalized parking distances in PARKING_DIRECTIONS order")
        # lidar readings
        self._lidar_data = lidar_data
        # ego telemetry
        self._ego = ego
        ground_z, ego_bounds = lidar_filter_geometry(ego)
        self._lidar = lidar_sectors(
            lidar_data.raw_data,
            ground_z=ground_z,
            ego_bounds=ego_bounds,
        )

    @property
    def parking(self) -> np.ndarray:
        """One frame of distances from the eight sensors around the ego footprint."""
        return self._parking.copy()

    @property
    def lidar(self) -> np.ndarray:
        """Nearest distance in four height bands and 72 angular sectors."""
        return self._lidar.copy()

