"""Live window for matched RGB and LiDAR frames."""

import tkinter as tk
import carla
from PIL import ImageTk

from .camera import Camera
from .lidar_projection import project_lidar_to_camera


class LidarPreview:
    def __init__(self, ego: carla.Vehicle) -> None:
        self._camera = Camera(ego)
        try:
            self._window = tk.Tk()
        except BaseException:
            self._camera.close()
            raise
        try:
            self._window.title("CARLA | RGB + LiDAR")
            self._window.protocol("WM_DELETE_WINDOW", self._request_close)
            self._window.bind("<Escape>", self._request_close)
            self._label = tk.Label(self._window, text="Waiting for camera frames...")
            self._label.pack()
        except BaseException:
            self.close()
            raise
        self._open = True
        self._scans: dict[int, carla.LidarMeasurement] = {}
        self._photo: ImageTk.PhotoImage | None = None

    def _request_close(self, _event: tk.Event | None = None) -> None:
        self._open = False

    def update(self, scan: carla.LidarMeasurement) -> bool:
        self._window.update()
        if not self._open:
            return False

        # RGB rendering can lag behind LiDAR by several simulation ticks.
        self._scans[scan.frame] = scan
        if len(self._scans) > 20:
            del self._scans[next(iter(self._scans))]
        match = None
        while self._camera.frames:
            image = self._camera.frames.popleft()
            matched_scan = self._scans.pop(image.frame, None)
            if matched_scan is not None:
                match = image, matched_scan
        if match is not None:
            overlay = project_lidar_to_camera(*match, horizontal_fov=self._camera.fov)
            self._photo = ImageTk.PhotoImage(overlay, master=self._window)
            self._label.configure(image=self._photo, text="")
        return True

    def close(self) -> None:
        try:
            self._camera.close()
        finally:
            self._window.destroy()
