"""Generate parked obstacles around one gap on an arbitrarily oriented street."""

from __future__ import annotations

from dataclasses import dataclass
import math
import random

import carla

from .lanes import DEFAULT_TOWN05_LANE, ParkingLane


class ParkingSpace:
    """Backwards-compatible constants for the original Town05_Opt lane."""

    start = carla.Location(187.0, -94.0, 0.0)
    end = carla.Location(184.0, 94.0, 0.0)
    width = abs(start.x - end.x)
    length = abs(start.y - end.y)
    x_axis = (start.x + end.x) / 2


class GoalSpot:
    def __init__(
        self,
        vehicle: carla.Vehicle,
        *,
        extra_length_m: float = 2.0,
    ):
        if extra_length_m < 0.0:
            raise ValueError("extra_length_m must be non-negative")
        ext = vehicle.bounding_box.extent
        self.length = 2.0 * ext.x
        self.width = 2.0 * ext.y
        self.extra_length_m = extra_length_m

    def dimensions(self) -> tuple[float, float]:
        # Leave extra space for parking maneuvers.
        return self.length + self.extra_length_m, self.width


@dataclass(frozen=True)
class ParkingScenario:
    seed: int
    lane: ParkingLane
    gap_center: carla.Location
    gap_center_s: float
    gap_length: float
    vehicles: tuple[carla.Vehicle, ...]


class Generator:
    def __init__(self, world: carla.World, seed: int | None = None) -> None:
        self._world = world
        self._seed = seed if seed is not None else random.randrange(2**32)
        self._rnd = random.Random(self._seed)
        self._vehicles: list[carla.Vehicle] = []
        self._blueprint_dimensions: dict[str, tuple[float, float]] = {}
        self._blueprints = sorted(
            (
                blueprint
                for blueprint in world.get_blueprint_library().filter("vehicle.*")
                if blueprint.has_attribute("number_of_wheels")
                and blueprint.get_attribute("number_of_wheels").as_int() == 4
            ),
            key=lambda blueprint: blueprint.id,
        )
        if not self._blueprints:
            raise RuntimeError("No four-wheel vehicle blueprints available")

    def generate_vehicle(
        self,
        blueprint: carla.ActorBlueprint | None = None,
        *,
        lane: ParkingLane = DEFAULT_TOWN05_LANE,
    ) -> carla.Vehicle:
        chosen = blueprint or self._rnd.choice(self._blueprints)
        # Keep staging clear of tall parked vehicles and allow another slot
        # while CARLA processes the previous vehicle's move.
        for height in (15.0, 25.0, 35.0):
            staging = carla.Transform(
                carla.Location(lane.origin_x, lane.origin_y, lane.origin_z + height)
            )
            vehicle = self._world.try_spawn_actor(chosen, staging)
            if vehicle is not None:
                break
        else:
            raise RuntimeError(f"No free staging position for {chosen.id}")
        if not isinstance(vehicle, carla.Vehicle):
            vehicle.destroy()
            raise TypeError(f"{chosen.id} did not spawn a vehicle")
        self._vehicles.append(vehicle)
        vehicle.set_simulate_physics(False)
        return vehicle

    def _destroy_last_vehicle(self) -> None:
        vehicle = self._vehicles[-1]
        if vehicle.is_alive and not vehicle.destroy():
            raise RuntimeError(f"Could not destroy parked vehicle {vehicle.id}")
        self._vehicles.pop()

    def close(self) -> None:
        """Destroy only vehicles created by this generator."""
        failed = []
        errors = []
        for vehicle in reversed(self._vehicles):
            try:
                if vehicle.is_alive and not vehicle.destroy():
                    raise RuntimeError(f"Could not destroy parked vehicle {vehicle.id}")
            except RuntimeError as error:
                failed.append(vehicle)
                errors.append(error)
        self._vehicles = failed
        if errors:
            raise ExceptionGroup("Could not clean up parked vehicles", errors)

    def _fill_side(
        self,
        lane: ParkingLane,
        gap_edge_s: float,
        end_s: float,
        spacing_max: float,
        min_ego_span: float,
        *,
        lateral_jitter_m: float,
        yaw_jitter_degrees: float,
    ) -> bool:
        first_vehicle = len(self._vehicles)
        for _ in range(12):
            if self._try_fill_side(
                lane,
                gap_edge_s,
                end_s,
                spacing_max,
                min_ego_span,
                lateral_jitter_m=lateral_jitter_m,
                yaw_jitter_degrees=yaw_jitter_degrees,
            ):
                return True
            while len(self._vehicles) > first_vehicle:
                self._destroy_last_vehicle()
        return False

    def _try_fill_side(
        self,
        lane: ParkingLane,
        gap_edge_s: float,
        end_s: float,
        spacing_max: float,
        min_ego_span: float,
        *,
        lateral_jitter_m: float,
        yaw_jitter_degrees: float,
    ) -> bool:
        direction = 1 if end_s > gap_edge_s else -1
        cursor = gap_edge_s
        spacing = 0.0

        while direction * (end_s - cursor) >= min_ego_span:
            remaining = direction * (end_s - cursor)
            min_gap = 0.5 if spacing else 0.0
            max_length = remaining - min_gap
            if max_length <= 0.0:
                return False

            candidates = [
                blueprint
                for blueprint in self._blueprints
                if self._blueprint_fits(blueprint.id, lane.width_m, max_length)
            ]
            if not candidates:
                return False
            self._rnd.shuffle(candidates)

            placed = False
            for blueprint in candidates[:12]:
                vehicle = self.generate_vehicle(blueprint, lane=lane)
                ext = vehicle.bounding_box.extent
                self._blueprint_dimensions[blueprint.id] = (2.0 * ext.y, 2.0 * ext.x)

                yaw_jitter = (
                    self._rnd.uniform(-yaw_jitter_degrees, yaw_jitter_degrees)
                    if yaw_jitter_degrees > 0.0
                    else 0.0
                )
                # Compute corners in lane-local (s, l) coordinates directly by
                # rotating the bounding box by only the relative yaw jitter.
                local_transform = carla.Transform(
                    carla.Location(),
                    carla.Rotation(yaw=yaw_jitter),
                )
                corners = vehicle.bounding_box.get_world_vertices(local_transform)
                min_s = min(corner.x for corner in corners)
                max_s = max(corner.x for corner in corners)
                min_l = min(corner.y for corner in corners)
                max_l = max(corner.y for corner in corners)
                width = max_l - min_l
                length = max_s - min_s
                if width > lane.width_m or length > max_length:
                    if yaw_jitter != 0.0:
                        # Retry unrotated before discarding the blueprint.
                        yaw_jitter = 0.0
                        corners = vehicle.bounding_box.get_world_vertices(
                            carla.Transform()
                        )
                        min_s = min(corner.x for corner in corners)
                        max_s = max(corner.x for corner in corners)
                        min_l = min(corner.y for corner in corners)
                        max_l = max(corner.y for corner in corners)
                        width = max_l - min_l
                        length = max_s - min_s
                    if width > lane.width_m or length > max_length:
                        self._destroy_last_vehicle()
                        continue

                max_lateral_shift = max(0.0, (lane.width_m - width) / 2.0)
                effective_lateral_jitter = min(lateral_jitter_m, max_lateral_shift)
                l_center = (
                    self._rnd.uniform(
                        -effective_lateral_jitter,
                        effective_lateral_jitter,
                    )
                    if effective_lateral_jitter > 0.0
                    else 0.0
                )

                near_edge = cursor + direction * min(spacing, remaining - length)
                far_edge = near_edge + direction * length
                near_offset = min_s if direction > 0 else max_s
                s_origin = near_edge - near_offset
                l_origin = l_center - (min_l + max_l) / 2.0
                world_x, world_y = lane.to_world_xy(s_origin, l_origin)
                location = carla.Location(world_x, world_y, lane.origin_z)
                rotation = carla.Rotation(yaw=lane.yaw_degrees + yaw_jitter)
                vehicle.set_transform(carla.Transform(location, rotation))
                cursor = far_edge
                spacing = self._rnd.uniform(0.5, spacing_max)
                placed = True
                break

            if not placed:
                return False

        return spacing > 0.0

    def _blueprint_fits(
        self,
        blueprint_id: str,
        max_width: float,
        max_length: float,
    ) -> bool:
        dimensions = self._blueprint_dimensions.get(blueprint_id)
        if dimensions is None:
            return True
        width, length = dimensions
        return width <= max_width and length <= max_length

    def generate_scenario(
        self,
        ego: carla.Vehicle,
        *,
        lane: ParkingLane = DEFAULT_TOWN05_LANE,
        gap_extra_length_m: float = 2.0,
        obstacle_lateral_jitter_m: float = 0.0,
        obstacle_yaw_jitter_degrees: float = 0.0,
    ) -> ParkingScenario:
        """Populate ``lane`` and return the gap geometry and parked vehicles."""
        if not math.isfinite(obstacle_lateral_jitter_m) or obstacle_lateral_jitter_m < 0.0:
            raise ValueError("obstacle_lateral_jitter_m must be finite and non-negative")
        if not math.isfinite(obstacle_yaw_jitter_degrees) or obstacle_yaw_jitter_degrees < 0.0:
            raise ValueError("obstacle_yaw_jitter_degrees must be finite and non-negative")

        self.close()
        self._rnd.seed(self._seed)
        goal = GoalSpot(ego, extra_length_m=gap_extra_length_m)
        gap_length, _ = goal.dimensions()
        center_clearance = 10.0 + gap_length / 2.0
        min_s = center_clearance
        max_s = lane.length_m - center_clearance
        # A shorter free interval cannot contain the ego footprint at any yaw.
        min_ego_span = min(goal.length, goal.width)
        spacing_max = min(1.0, min_ego_span / 2.0)
        if min_s > max_s or goal.width > lane.width_m or spacing_max < 0.5:
            raise ValueError("Ego or parking gap does not fit the configured lane")

        try:
            for _ in range(20):
                center_s = self._rnd.uniform(min_s, max_s)
                lower_edge = center_s - gap_length / 2.0
                upper_edge = center_s + gap_length / 2.0
                if self._fill_side(
                    lane,
                    lower_edge,
                    0.0,
                    spacing_max,
                    min_ego_span,
                    lateral_jitter_m=obstacle_lateral_jitter_m,
                    yaw_jitter_degrees=obstacle_yaw_jitter_degrees,
                ):
                    if self._fill_side(
                        lane,
                        upper_edge,
                        lane.length_m,
                        spacing_max,
                        min_ego_span,
                        lateral_jitter_m=obstacle_lateral_jitter_m,
                        yaw_jitter_degrees=obstacle_yaw_jitter_degrees,
                    ):
                        gap_x, gap_y = lane.to_world_xy(center_s, 0.0)
                        return ParkingScenario(
                            seed=self._seed,
                            lane=lane,
                            gap_center=carla.Location(gap_x, gap_y, lane.origin_z),
                            gap_center_s=center_s,
                            gap_length=gap_length,
                            vehicles=tuple(self._vehicles),
                        )
                self.close()
            raise RuntimeError(
                f"Could not fill both sides of lane {lane.name!r} for seed {self._seed}"
            )
        except BaseException:
            self.close()
            raise
