"""RGB camera attached to ego for the live LiDAR overlay."""

from collections import deque

import carla


class Camera:
    """
    Abstraction over carla.sensor.camera.rgb
    """
    def __init__(self, ego: carla.Vehicle):
        world = ego.get_world()
        self._camera_bp = world.get_blueprint_library().find("sensor.camera.rgb")
        self._camera_bp.set_attribute("image_size_x", str(self.image_size_x))
        self._camera_bp.set_attribute("image_size_y", str(self.image_size_y))
        self._camera_bp.set_attribute("sensor_tick", "0")

        actor = world.spawn_actor(
            self._camera_bp,
            carla.Transform(carla.Location(x=1.6, z=1.6)),
            attach_to=ego,
            attachment_type=carla.AttachmentType.Rigid,
        )
        if not isinstance(actor, carla.Sensor):
            actor.destroy()
            raise TypeError("RGB blueprint did not spawn a sensor")
        self._camera = actor
        self.frames: deque[carla.Image] = deque(maxlen=20)
        try:
            actor.listen(self.frames.append)
        except BaseException:
            self.close()
            raise

    def close(self) -> None:
        if self._camera.is_alive:
            try:
                self._camera.stop()
            finally:
                self._camera.destroy()

    @property
    def image_size_x(self) -> int:
        return 1024

    @property
    def image_size_y(self) -> int:
        return 768

    @property
    def fov(self) -> float:
        return self._camera_bp.get_attribute("fov").as_float()

    @property
    def as_camera(self):
        return self._camera
