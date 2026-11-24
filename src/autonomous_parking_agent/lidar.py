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
        channels = 32
        samples_per_rotation = 720  # 0.5 degrees per horizontal step per channel
        attributes = {
            "horizontal_fov": "360",
            "rotation_frequency": str(1 / step),
            "sensor_tick": "0",
            "channels": str(channels),
            "range": "20",
            "points_per_second": str(round(channels * samples_per_rotation / step)),
            "upper_fov": "10",
            "lower_fov": "-55",
            "dropoff_general_rate": "0",
            "dropoff_zero_intensity": "0",
        }
        for name, value in attributes.items():
            blueprint.set_attribute(name, value)

        roof_z = max(
            corner.z for corner in ego.bounding_box.get_world_vertices(carla.Transform())
        )
        mount = carla.Transform(carla.Location(z=roof_z + 0.2))
        self._lidar = world.spawn_actor(
            blueprint, mount, attach_to=ego, attachment_type=carla.AttachmentType.Rigid
        )
        if not isinstance(self._lidar, carla.Sensor):
            self._lidar.destroy()
            raise TypeError("LiDAR blueprint did not spawn a sensor")

        self._sensor = self._lidar
        self._scans: Queue[carla.LidarMeasurement] = Queue()
        try:
            self._lidar.listen(self._scans.put)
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

    @property
    def as_lidar(self):
        return self._lidar
