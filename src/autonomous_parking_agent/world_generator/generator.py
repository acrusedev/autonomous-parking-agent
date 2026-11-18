"""Generate parked obstacles around one gap on a straight parking lane."""

import random
from dataclasses import dataclass

import carla


class ParkingSpace:
    start = carla.Location(187.0, -94.0, 0.0)
    end = carla.Location(184.0, 94.0, 0.0)
    width = abs(start.x - end.x)
    length = abs(start.y - end.y)
    x_axis = (start.x + end.x) / 2


class GoalSpot:
    def __init__(self, vehicle: carla.Vehicle):
        ext = vehicle.bounding_box.extent
        self.length = 2.0 * ext.x
        self.width = 2.0 * ext.y

    def dimensions(self) -> tuple[float, float]:
        # Leave extra space for parking maneuvers.
        return self.length + 2.0, self.width


@dataclass(frozen=True)
class ParkingScenario:
    seed: int
    gap_center: carla.Location
    gap_length: float
    vehicles: tuple[carla.Vehicle, ...]


class Generator:
    def __init__(self, world: carla.World, seed: int | None = None) -> None:
        self._world = world
        self._seed = seed if seed is not None else random.randrange(2**32)
        self._rnd = random.Random(self._seed)
        self._vehicles: list[carla.Vehicle] = []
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

    def generate_vehicle(self) -> carla.Vehicle:
        blueprint = self._rnd.choice(self._blueprints)
        start = ParkingSpace.start
        # Keep staging clear of tall parked vehicles and allow another slot
        # while CARLA processes the previous vehicle's move.
        for height in (15.0, 25.0, 35.0):
            staging = carla.Transform(carla.Location(start.x, start.y, start.z + height))
            vehicle = self._world.try_spawn_actor(blueprint, staging)
            if vehicle is not None:
                break
        else:
            raise RuntimeError(f"No free staging position for {blueprint.id}")
        if not isinstance(vehicle, carla.Vehicle):
            vehicle.destroy()
            raise TypeError(f"{blueprint.id} did not spawn a vehicle")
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
        space: ParkingSpace,
        gap_edge: float,
        end: float,
        spacing_max: float,
        min_ego_span: float,
    ) -> bool:
        first_vehicle = len(self._vehicles)
        for _ in range(12):
            if self._try_fill_side(space, gap_edge, end, spacing_max, min_ego_span):
                return True
            while len(self._vehicles) > first_vehicle:
                self._destroy_last_vehicle()
        return False

    def _try_fill_side(
        self,
        space: ParkingSpace,
        gap_edge: float,
        end: float,
        spacing_max: float,
        min_ego_span: float,
    ) -> bool:
        direction = 1 if end > gap_edge else -1
        rotation = carla.Rotation(yaw=90.0)
        relative_transform = carla.Transform(carla.Location(), rotation)
        cursor = gap_edge
        spacing = 0.0

        while direction * (end - cursor) >= min_ego_span:
            vehicle = self.generate_vehicle()
            corners = vehicle.bounding_box.get_world_vertices(relative_transform)
            min_x = min(corner.x for corner in corners)
            max_x = max(corner.x for corner in corners)
            min_y = min(corner.y for corner in corners)
            max_y = max(corner.y for corner in corners)
            if max_x - min_x > space.width:
                self._destroy_last_vehicle()
                return False

            length = max_y - min_y
            remaining = direction * (end - cursor)
            if remaining < length + (0.5 if spacing else 0.0):
                self._destroy_last_vehicle()
                return False

            near_edge = cursor + direction * min(spacing, remaining - length)
            far_edge = near_edge + direction * length
            near_offset = min_y if direction > 0 else max_y
            location = carla.Location(
                space.x_axis - (min_x + max_x) / 2,
                near_edge - near_offset,
                space.start.z,
            )
            vehicle.set_transform(carla.Transform(location, rotation))
            cursor = far_edge
            spacing = self._rnd.uniform(0.5, spacing_max)

        return spacing > 0.0

    def generate_scenario(self, ego: carla.Vehicle) -> ParkingScenario:
        """Populate the lane and return the gap geometry and parked vehicles."""
        self.close()
        self._rnd.seed(self._seed)
        space = ParkingSpace()
        goal = GoalSpot(ego)
        gap_length, _ = goal.dimensions()
        y_start, y_end = sorted((space.start.y, space.end.y))
        center_clearance = 10.0 + gap_length / 2.0
        min_y = y_start + center_clearance
        max_y = y_end - center_clearance
        # A shorter free interval cannot contain the ego footprint at any yaw.
        min_ego_span = min(goal.length, goal.width)
        spacing_max = min(1.0, min_ego_span / 2.0)
        if min_y > max_y or goal.width > space.width or spacing_max < 0.5:
            raise ValueError("Ego or parking gap does not fit the configured lane")

        try:
            for _ in range(4):
                center_y = self._rnd.uniform(min_y, max_y)
                lower_edge = center_y - gap_length / 2.0
                upper_edge = center_y + gap_length / 2.0
                if self._fill_side(space, lower_edge, y_start, spacing_max, min_ego_span):
                    if self._fill_side(space, upper_edge, y_end, spacing_max, min_ego_span):
                        return ParkingScenario(
                            seed=self._seed,
                            gap_center=carla.Location(space.x_axis, center_y, space.start.z),
                            gap_length=gap_length,
                            vehicles=tuple(self._vehicles),
                        )
                self.close()
            raise RuntimeError(f"Could not fill both sides of the lane for seed {self._seed}")
        except BaseException:
            self.close()
            raise
