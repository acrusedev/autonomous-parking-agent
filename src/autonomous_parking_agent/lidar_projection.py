"""Project synchronized CARLA LiDAR points onto an RGB camera frame.

Adapted from CARLA's lidar_to_camera.py example.
"""

from pathlib import Path
from typing import TYPE_CHECKING

import numpy as np
from matplotlib import colormaps
from PIL import Image, ImageDraw

if TYPE_CHECKING:
    import carla


def project_lidar_to_camera(
    image: carla.Image,
    scan: carla.LidarMeasurement,
    horizontal_fov: float,
    *,
    dot_radius: int = 1,
    output_path: str | Path | None = None,
) -> Image.Image:
    """Return an RGB overlay and optionally save it to disk."""
    if image.frame != scan.frame:
        raise ValueError(f"Camera frame {image.frame} differs from LiDAR frame {scan.frame}")
    if not 0 < horizontal_fov < 180:
        raise ValueError("Camera horizontal FOV must be between 0 and 180 degrees")
    if dot_radius < 0:
        raise ValueError("Dot radius must be non-negative")

    width, height = image.width, image.height
    bgra = np.frombuffer(image.raw_data, dtype=np.uint8).reshape(height, width, 4)
    overlay = Image.fromarray(np.ascontiguousarray(bgra[:, :, 2::-1]))
    points = np.frombuffer(scan.raw_data, dtype="<f4").reshape(-1, 4)

    camera_from_world = np.asarray(image.transform.get_inverse_matrix())
    world_from_lidar = np.asarray(scan.transform.get_matrix())
    camera_from_lidar = camera_from_world @ world_from_lidar
    camera_points = points[:, :3] @ camera_from_lidar[:3, :3].T + camera_from_lidar[:3, 3]

    in_front = (camera_points[:, 0] > 0) & np.isfinite(camera_points).all(axis=1)
    depth, right, up = camera_points[in_front].T
    focal = width / (2 * np.tan(np.deg2rad(horizontal_fov) / 2))
    u = width / 2 + focal * (right / depth)
    v = height / 2 - focal * (up / depth)
    visible = (u >= 0) & (u < width) & (v >= 0) & (v < height)
    pixels = np.column_stack((u[visible], v[visible])).astype(int)
    intensity = points[in_front, 3][visible]
    colors = colormaps["viridis"](np.clip(4 * intensity - 3, 0, 1), bytes=True)

    # Paint nearer returns last when points overlap in the image.
    draw = ImageDraw.Draw(overlay)
    for index in np.argsort(-depth[visible]):
        x, y = map(int, pixels[index])
        color = tuple(map(int, colors[index, :3]))
        if dot_radius == 0:
            draw.point((x, y), fill=color)
        else:
            draw.rectangle(
                (x - dot_radius, y - dot_radius, x + dot_radius, y + dot_radius),
                fill=color,
            )

    if output_path is not None:
        overlay.save(output_path)
    return overlay
