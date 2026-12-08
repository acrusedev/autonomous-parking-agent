"""Tests for CARLA-independent parking environment configuration and reward."""

import unittest

from autonomous_parking_agent.parking_env import (
    ParkingEnv,
    ParkingEnvConfig,
    compute_step_reward,
    parking_potential,
)


def _rollout_returns(
    poses: list[tuple[float, float]],
    *,
    config: ParkingEnvConfig,
    success: bool = False,
    collision: bool = False,
) -> tuple[float, float, list[float]]:
    """Simulate reward accumulation along a sequence of ``(distance_m, yaw_deg)`` poses."""
    previous_potential = parking_potential(
        distance_m=poses[0][0],
        yaw_error_degrees=poses[0][1],
        config=config,
    )
    undiscounted = 0.0
    discounted = 0.0
    gamma_power = 1.0
    step_rewards: list[float] = []
    for index, (distance_m, yaw_deg) in enumerate(poses[1:], start=1):
        is_last = index == len(poses) - 1
        step_success = is_last and success
        step_collision = is_last and collision
        terminated = step_success or step_collision
        current_potential = parking_potential(
            distance_m=distance_m,
            yaw_error_degrees=yaw_deg,
            config=config,
        )
        reward, _, previous_potential = compute_step_reward(
            previous_potential=previous_potential,
            current_potential=current_potential,
            terminated=terminated,
            success=step_success,
            collision=step_collision,
            config=config,
        )
        step_rewards.append(reward)
        undiscounted += reward
        discounted += gamma_power * reward
        gamma_power *= config.shaping_gamma
    return undiscounted, discounted, step_rewards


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
            {"potential_distance_scale_m": 0.0},
            {"potential_distance_weight": -1.0},
            {"potential_near_weight": -0.1},
            {"potential_near_scale_m": 0.0},
            {"telemetry_speed_scale_mps": 0.0},
        )
        for values in invalid_configs:
            with self.subTest(values=values):
                with self.assertRaises(ValueError):
                    ParkingEnvConfig(**values)

    def test_wraps_angle_around_180_degrees(self) -> None:
        self.assertAlmostEqual(ParkingEnv._wrapped_degrees(190.0), -170.0)
        self.assertAlmostEqual(ParkingEnv._wrapped_degrees(-190.0), 170.0)


class ParkingRewardTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = ParkingEnvConfig()

    def test_potential_is_non_negative_bounded_and_peaks_at_aligned_goal(self) -> None:
        max_potential = (
            self.config.potential_distance_weight
            + self.config.potential_near_weight
        )
        at_goal = parking_potential(
            distance_m=0.0,
            yaw_error_degrees=0.0,
            config=self.config,
        )
        misaligned = parking_potential(
            distance_m=0.0,
            yaw_error_degrees=180.0,
            config=self.config,
        )
        far_away = parking_potential(
            distance_m=150.0,
            yaw_error_degrees=0.0,
            config=self.config,
        )
        beyond_street = parking_potential(
            distance_m=500.0,
            yaw_error_degrees=90.0,
            config=self.config,
        )

        self.assertAlmostEqual(at_goal, max_potential)
        self.assertLess(max_potential, self.config.success_reward)
        self.assertGreater(at_goal, misaligned)
        self.assertGreater(misaligned, far_away)
        self.assertGreater(far_away, beyond_street)
        self.assertGreaterEqual(beyond_street, 0.0)

    def test_collision_is_always_strongly_negative_even_far_from_gap(self) -> None:
        for distance_m in (180.0, 150.0, 10.0, 0.5):
            with self.subTest(distance_m=distance_m):
                undiscounted, discounted, step_rewards = _rollout_returns(
                    [(distance_m, 0.0), (distance_m, 0.0)],
                    config=self.config,
                    collision=True,
                )
                self.assertLessEqual(step_rewards[-1], self.config.collision_penalty)
                self.assertLessEqual(undiscounted, self.config.collision_penalty)
                self.assertLessEqual(discounted, self.config.collision_penalty)

    def test_standing_still_never_accumulates_positive_reward(self) -> None:
        for distance_m in (150.0, 50.0, 1.0):
            with self.subTest(distance_m=distance_m):
                poses = [(distance_m, 0.0)] * 1201
                undiscounted, discounted, step_rewards = _rollout_returns(
                    poses,
                    config=self.config,
                )
                self.assertTrue(all(reward < 0.0 for reward in step_rewards))
                self.assertLess(undiscounted, 0.0)
                self.assertLess(discounted, 0.0)

    def test_oscillation_and_passing_gap_are_penalized_and_worse_than_success(self) -> None:
        start_distance = 120.0
        # Approach from 120 m at 0.5 m/step (5 m/s), then hold inside the gap for 1 s.
        approach = [(start_distance - 0.5 * step, 0.0) for step in range(241)]
        success_poses = approach + [(0.0, 0.0)] * 10
        success_undisc, success_disc, success_steps = _rollout_returns(
            success_poses,
            config=self.config,
            success=True,
        )

        # Standing still for the full episode from the same start.
        idle_undisc, idle_disc, _ = _rollout_returns(
            [(start_distance, 0.0)] * 1201,
            config=self.config,
        )

        # Immediate collision from the same start.
        crash_undisc, crash_disc, _ = _rollout_returns(
            [(start_distance, 0.0), (start_distance, 0.0)],
            config=self.config,
            collision=True,
        )

        # Oscillating back and forth near the start.
        oscillation_poses = [(start_distance, 0.0)]
        for _ in range(100):
            oscillation_poses.extend(
                [(start_distance - 2.0, 0.0), (start_distance, 0.0)]
            )
        osc_undisc, osc_disc, _ = _rollout_returns(
            oscillation_poses,
            config=self.config,
        )

        # Driving past the gap without stopping.
        pass_poses = approach + [(0.5 * step, 0.0) for step in range(1, 101)]
        pass_undisc, pass_disc, _ = _rollout_returns(
            pass_poses,
            config=self.config,
        )

        self.assertGreater(success_steps[-1], 0.0)
        self.assertGreater(success_undisc, 0.0)
        self.assertGreater(success_disc, idle_disc)
        self.assertGreater(success_disc, pass_disc)
        self.assertGreater(success_disc, osc_disc)
        self.assertGreater(idle_disc, crash_disc)
        self.assertLess(osc_undisc, 0.0)
        self.assertLess(pass_undisc, success_undisc)

    def test_timeout_truncation_does_not_zero_potential(self) -> None:
        potential = parking_potential(
            distance_m=10.0,
            yaw_error_degrees=0.0,
            config=self.config,
        )
        _, components, next_potential = compute_step_reward(
            previous_potential=potential,
            current_potential=potential,
            terminated=False,
            success=False,
            collision=False,
            config=self.config,
        )

        self.assertAlmostEqual(next_potential, potential)
        self.assertAlmostEqual(
            components["shaping"],
            (self.config.shaping_gamma - 1.0) * potential,
        )

    def test_collision_takes_precedence_over_success_in_reward(self) -> None:
        potential = parking_potential(
            distance_m=0.0,
            yaw_error_degrees=0.0,
            config=self.config,
        )
        reward, components, next_potential = compute_step_reward(
            previous_potential=potential,
            current_potential=potential,
            terminated=True,
            success=True,
            collision=True,
            config=self.config,
        )

        self.assertEqual(next_potential, 0.0)
        self.assertEqual(components["success"], 0.0)
        self.assertEqual(components["collision"], self.config.collision_penalty)
        self.assertLess(reward, self.config.collision_penalty)


if __name__ == "__main__":
    unittest.main()
