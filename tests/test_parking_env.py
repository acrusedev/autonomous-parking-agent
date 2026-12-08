"""Tests for CARLA-independent parking environment configuration."""

import unittest

from autonomous_parking_agent.parking_env import ParkingEnv, ParkingEnvConfig


class ParkingEnvConfigTests(unittest.TestCase):
    def test_default_policy_timing_is_ten_hertz(self) -> None:
        config = ParkingEnvConfig()

        self.assertAlmostEqual(config.action_seconds, 0.1)
        self.assertEqual(config.max_episode_steps, 1200)

    def test_rejects_inconsistent_values(self) -> None:
        invalid_configs = (
            {"physics_steps_per_action": 0},
            {"episode_seconds": 0.0},
            {"parking_margin_m": -0.1},
            {"success_angle_degrees": 181.0},
            {"shaping_gamma": 1.01},
            {"telemetry_speed_scale_mps": 0.0},
        )
        for values in invalid_configs:
            with self.subTest(values=values):
                with self.assertRaises(ValueError):
                    ParkingEnvConfig(**values)

    def test_wraps_angle_around_180_degrees(self) -> None:
        self.assertAlmostEqual(ParkingEnv._wrapped_degrees(190.0), -170.0)
        self.assertAlmostEqual(ParkingEnv._wrapped_degrees(-190.0), 170.0)


if __name__ == "__main__":
    unittest.main()
