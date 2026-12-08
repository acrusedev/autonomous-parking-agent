"""Tests for observation preprocessing without a running CARLA server."""

import unittest

import numpy as np

from autonomous_parking_agent.observation.observation_space import (
    LIDAR_HEIGHT_BANDS,
    lidar_sectors,
)


class LidarSectorsTests(unittest.TestCase):
    def test_nonempty_read_only_buffer_uses_horizontal_distance(self) -> None:
        points = np.asarray(
            (
                (3.0, 4.0, 0.5, 1.0),
                (6.0, 8.0, 1.0, 1.0),
            ),
            dtype="<f4",
        )

        sectors = lidar_sectors(
            points.tobytes(),
            ground_z=0.0,
            sector_count=8,
            range_m=20.0,
        )

        self.assertEqual(sectors.shape, (LIDAR_HEIGHT_BANDS, 8))
        self.assertTrue(np.isclose(sectors, 0.25).any())
        self.assertTrue(np.isclose(sectors, 0.5).any())

    def test_float32_rounding_at_sector_boundaries_stays_in_grid(self) -> None:
        sector_count = 72
        sector_width = 2 * np.pi / sector_count
        angles = (
            np.arange(sector_count, dtype=np.float64) * sector_width
            - sector_width / 2
        )
        angles = np.concatenate(
            (
                angles,
                np.nextafter(angles, -np.inf),
                np.nextafter(angles, np.inf),
            )
        )
        points = np.column_stack(
            (
                5.0 * np.cos(angles),
                5.0 * np.sin(angles),
                np.full_like(angles, 0.5),
                np.ones_like(angles),
            )
        ).astype("<f4")

        sectors = lidar_sectors(
            points.tobytes(),
            ground_z=0.0,
            sector_count=sector_count,
            range_m=20.0,
        )

        self.assertEqual(sectors.shape, (LIDAR_HEIGHT_BANDS, sector_count))
        self.assertTrue(np.isfinite(sectors).all())


if __name__ == "__main__":
    unittest.main()
