"""Frame-aligned 360-degree LiDAR scans in ego-mounted sensor coordinates."""

import math
from queue import Empty, Queue
from time import monotonic

import carla


class EgoLidar:
    def __init__(self, ego: carla.Vehicle) -> None:
        world = ego.get_world()
        settings = world.get_settings()
        step = settings.fixed_delta_seconds
        if not settings.synchronous_mode or step is None or not math.isfinite(step) or step <= 0:
            raise ValueError("LiDAR requires a synchronous world with a positive fixed step")

        blueprint = world.get_blueprint_library().find("sensor.lidar.ray_cast")
        attributes = {
            "horizontal_fov": "360",
            "rotation_frequency": str(1 / step),
            "sensor_tick": "0",
            "channels": "16",
            "range": "20",
            "points_per_second": "57600",
            "upper_fov": "0",
            "lower_fov": "-30",
            "dropoff_general_rate": "0",
            "dropoff_zero_intensity": "0",
        }
        for name, value in attributes.items():
            blueprint.set_attribute(name, value)

        roof_z = max(
            corner.z for corner in ego.bounding_box.get_world_vertices(carla.Transform())
        )
        mount = carla.Transform(carla.Location(z=roof_z + 0.1))
        actor = world.spawn_actor(
            blueprint, mount, attach_to=ego, attachment_type=carla.AttachmentType.Rigid
        )
        if not isinstance(actor, carla.Sensor):
            actor.destroy()
            raise TypeError("LiDAR blueprint did not spawn a sensor")

        self._sensor = actor
        self._scans: Queue[carla.LidarMeasurement] = Queue()
        try:
            actor.listen(self._scans.put)
        except BaseException:
            self.close()
            raise

    def read(self, frame: int, *, timeout: float = 2.0) -> carla.LidarMeasurement:
        """Wait for the requested frame and discard scans from earlier ticks."""
        deadline = monotonic() + timeout
        while True:
            try:
                scan = self._scans.get(timeout=max(0.0, deadline - monotonic()))
            except Empty as error:
                raise TimeoutError(f"No CARLA LiDAR scan for frame {frame}") from error
            if scan.frame == frame:
                return scan
            if scan.frame > frame:
                raise RuntimeError(f"Missing LiDAR frame {frame}, received {scan.frame}")

    def close(self) -> None:
        if self._sensor.is_alive:
            try:
                self._sensor.stop()
            finally:
                self._sensor.destroy()
