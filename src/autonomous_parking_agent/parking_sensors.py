"""Eight short-range distance measurements around the ego vehicle."""

import math

import carla

PARKING_DIRECTIONS = (
    "front", "front_right", "right", "rear_right",
    "rear", "rear_left", "left", "front_left",
)
_DIRECTION_OFFSETS = (
    (1, 0), (1, 1), (0, 1), (-1, 1),
    (-1, 0), (-1, -1), (0, -1), (1, -1),
)


def _mount_rays(
    box: carla.BoundingBox, range_m: float
) -> tuple[tuple[carla.Location, carla.Location], ...]:
    corners = box.get_world_vertices(carla.Transform())
    min_x, max_x = min(p.x for p in corners), max(p.x for p in corners)
    min_y, max_y = min(p.y for p in corners), max(p.y for p in corners)
    center_x, center_y = (min_x + max_x) / 2, (min_y + max_y) / 2
    half_x, half_y = (max_x - min_x) / 2, (max_y - min_y) / 2
    rays = []
    for x, y in _DIRECTION_OFFSETS:
        norm = math.hypot(x, y)
        dx, dy = x / norm, y / norm
        # Start just outside the ego footprint to avoid hitting its own body.
        start = carla.Location(
            center_x + x * half_x + 0.03 * dx,
            center_y + y * half_y + 0.03 * dy,
            box.location.z,
        )
        end = carla.Location(start.x + range_m * dx, start.y + range_m * dy, start.z)
        rays.append((start, end))
    return tuple(rays)


class ParkingSensors:
    def __init__(self, ego: carla.Vehicle, *, range_m: float = 5.0) -> None:
        if not math.isfinite(range_m) or range_m <= 0:
            raise ValueError("Parking sensor range must be positive and finite")
        self._world = ego.get_world()
        self._ego_id = ego.id
        self._range_m = range_m
        self._rays = _mount_rays(ego.bounding_box, range_m)

    def read(
        self, snapshot: carla.WorldSnapshot, *, draw_debug: bool = False
    ) -> tuple[float, ...]:
        """Return normalized distances in PARKING_DIRECTIONS order.

        Call with the latest snapshot while the synchronous world is paused.
        """
        ego = snapshot.find(self._ego_id)
        if ego is None:
            raise RuntimeError(f"Ego missing from CARLA frame {snapshot.frame}")
        transform = ego.get_transform()
        distances = []
        for local_start, local_end in self._rays:
            # CARLA transforms the input in place. Keep the mounts in ego coordinates.
            start = carla.Location(local_start.x, local_start.y, local_start.z)
            end = carla.Location(local_end.x, local_end.y, local_end.z)
            transform.transform(start)
            transform.transform(end)
            hits = self._world.cast_ray(start, end)
            hit = min((item.location for item in hits), key=start.distance, default=None)
            distance = self._range_m if hit is None else start.distance(hit)
            distances.append(min(distance / self._range_m, 1.0))
            if draw_debug:
                color = carla.Color(0, 255, 0) if hit is None else carla.Color(255, 0, 0)
                self._world.debug.draw_line(
                    start, end if hit is None else hit,
                    thickness=0.04,
                    color=color,
                    life_time=0.15,
                    persistent_lines=False,
                )
                if hit is not None:
                    self._world.debug.draw_point(
                        hit, size=0.08, color=color, life_time=0.15, persistent_lines=False
                    )
        return tuple(distances)
