"""Interactive 3D preview of individual LiDAR returns around the ego vehicle."""

from __future__ import annotations

import tkinter as tk
from typing import TYPE_CHECKING

import numpy as np
from matplotlib.backend_bases import MouseButton, MouseEvent
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from .observation.observation_space import (
    LIDAR_RANGE_M,
    lidar_filter_geometry,
)

if TYPE_CHECKING:
    import carla

_VIEW_ASPECT = (2 * LIDAR_RANGE_M, 2 * LIDAR_RANGE_M, 6)


class LidarCloudPreview:
    def __init__(self, ego: carla.Vehicle) -> None:
        self._window = tk.Tk()
        self._open = True
        self._drag_position: tuple[int, int] | None = None
        self._zoom = 1.0
        self._ground_z, self._ego_bounds = lidar_filter_geometry(ego)
        try:
            self._window.title("CARLA | LiDAR 3D (point colour = height)")
            self._window.protocol("WM_DELETE_WINDOW", self._request_close)
            self._window.bind("<Escape>", self._request_close)
            self._window.bind("<KeyPress-r>", self._reset_view)
            self._window.bind("<MouseWheel>", self._scroll)

            background = (0.05, 0.05, 0.05)
            figure = Figure(figsize=(9.6, 5.4), facecolor=background)
            axes = figure.add_axes((0, 0, 1, 1), projection="3d", facecolor=background)
            axes.set(
                xlim=(-LIDAR_RANGE_M, LIDAR_RANGE_M),
                ylim=(-LIDAR_RANGE_M, LIDAR_RANGE_M),
                zlim=(-1, 5),
            )
            axes.set_axis_off()
            axes.disable_mouse_rotation()
            axes.set_box_aspect(_VIEW_ASPECT)
            axes.view_init(elev=25, azim=-90)
            self._axes = axes

            self._cloud = axes.scatter(
                [], [], [], c=[], cmap="inferno", vmin=-0.05, vmax=1.75,
                s=3, linewidths=0, depthshade=False,
            )
            self._canvas = FigureCanvasTkAgg(figure, master=self._window)
            self._canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            self._canvas.mpl_connect("button_press_event", self._start_drag)
            self._canvas.mpl_connect("button_release_event", self._stop_drag)
            self._canvas.mpl_connect("motion_notify_event", self._orbit)
        except BaseException:
            self.close()
            raise

    def _request_close(self, _event: tk.Event | None = None) -> None:
        self._open = False

    def _start_drag(self, event: MouseEvent) -> None:
        if event.button == MouseButton.LEFT and event.inaxes is self._axes:
            self._drag_position = event.x, event.y

    def _stop_drag(self, event: MouseEvent) -> None:
        if event.button == MouseButton.LEFT:
            self._drag_position = None

    def _orbit(self, event: MouseEvent) -> None:
        if self._drag_position is None:
            return
        x, y = self._drag_position
        self._drag_position = event.x, event.y
        elevation = max(-89, min(89, self._axes.elev - (event.y - y) * 0.25))
        azimuth = self._axes.azim - (event.x - x) * 0.25
        self._axes.view_init(elev=elevation, azim=azimuth)
        self._canvas.draw_idle()

    def _scroll(self, event: tk.Event) -> None:
        steps = event.delta / 120
        self._zoom = float(np.clip(self._zoom * 1.15**steps, 0.35, 8.0))
        self._axes.set_box_aspect(_VIEW_ASPECT, zoom=self._zoom)
        self._canvas.draw_idle()

    def _reset_view(self, _event: tk.Event | None = None) -> None:
        self._zoom = 1.0
        self._drag_position = None
        self._axes.set_box_aspect(_VIEW_ASPECT)
        self._axes.view_init(elev=25, azim=-90)
        self._canvas.draw_idle()

    def update(self, scan: carla.LidarMeasurement) -> bool:
        self._window.update()
        if not self._open:
            return False

        points = np.frombuffer(scan.raw_data, dtype="<f4").reshape(-1, 4)
        x, y, z = points[:, :3].T
        min_x, max_x, min_y, max_y = self._ego_bounds
        on_ego = (min_x <= x) & (x <= max_x) & (min_y <= y) & (y <= max_y)
        keep = ~on_ego & np.isfinite(z) & (np.hypot(x, y) <= LIDAR_RANGE_M)
        heights = z[keep] - self._ground_z
        self._cloud.set_array(heights)
        self._cloud.set_offsets(np.column_stack((x[keep], -y[keep])))
        self._cloud.set_3d_properties(heights, zdir="z")
        self._canvas.draw_idle()
        return True

    def close(self) -> None:
        self._window.destroy()
