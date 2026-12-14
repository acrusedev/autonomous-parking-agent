"""Tests for CARLA-independent parking environment configuration and reward."""

from dataclasses import asdict
import json
import unittest

from autonomous_parking_agent.parking_env import (
    ParkingEnv,
    ParkingEnvConfig,
    background_layers_label,
    box_overshoot_distance,
    compute_step_reward,
    parking_potential,
    pose_penalty,
    resolve_background_layers,
    resolve_background_structures,
    select_approach_y,
    select_lane,
    standstill_brake_penalty,
)
from autonomous_parking_agent.world_generator.lanes import (
    DEFAULT_TOWN05_LANE,
    ParkingLane,
    resolve_lanes,
    resolve_train_lanes,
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
        current_pose_cost = pose_penalty(
            distance_m=distance_m,
            yaw_error_degrees=yaw_deg,
            config=config,
        )
        reward, _, previous_potential = compute_step_reward(
            previous_potential=previous_potential,
            current_potential=current_potential,
            pose_cost=current_pose_cost,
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
            {"hold_step_reward": -0.1},
            {"shaping_gamma": 1.01},
            {"potential_distance_scale_m": 0.0},
            {"potential_distance_weight": -1.0},
            {"potential_near_weight": -0.1},
            {"potential_near_scale_m": 0.0},
            {"pose_distance_weight": -0.1},
            {"pose_distance_scale_m": 0.0},
            {"pose_yaw_weight": -0.1},
            {"pose_yaw_scale_m": 0.0},
            {"pose_yaw_saturation_degrees": 0.0},
            {"standstill_penalty": -0.01},
            {"standstill_brake_penalty_weight": -0.01},
            {"diagnostic_goal_scale_m": 0.0},
            {"gap_extra_length_m": -0.5},
            {"map_name": "   "},
            {"lanes": ()},
            {
                "map_name": "Town03_Opt",
                "lanes": (DEFAULT_TOWN05_LANE,),
            },
            {"background_mode": "invalid"},
            {"obstacle_lateral_jitter_m": -0.1},
            {"obstacle_yaw_jitter_degrees": 50.0},
            {"ego_lateral_jitter_m": -0.1},
            {"ego_yaw_jitter_degrees": -1.0},
            {"approach_distance_min_m": 5.0},
            {"approach_distance_max_m": 15.0},
            {"approach_distance_min_m": -1.0, "approach_distance_max_m": 5.0},
            {"approach_distance_min_m": 15.0, "approach_distance_max_m": 5.0},
            {"telemetry_speed_scale_mps": 0.0},
        )
        for values in invalid_configs:
            with self.subTest(values=values):
                with self.assertRaises(ValueError):
                    ParkingEnvConfig(**values)

    def test_wraps_angle_around_180_degrees(self) -> None:
        self.assertAlmostEqual(ParkingEnv._wrapped_degrees(190.0), -170.0)
        self.assertAlmostEqual(ParkingEnv._wrapped_degrees(-190.0), 170.0)

    def test_select_approach_y_offsets_behind_gap_and_clamps_to_street_start(
        self,
    ) -> None:
        self.assertAlmostEqual(
            select_approach_y(
                gap_center_y=20.0,
                street_start_y=-102.0,
                approach_distance_m=8.5,
            ),
            11.5,
        )
        self.assertAlmostEqual(
            select_approach_y(
                gap_center_y=-80.0,
                street_start_y=-102.0,
                approach_distance_m=40.0,
            ),
            -102.0,
        )

    def test_resolve_background_structures_supports_fixed_and_random_modes(
        self,
    ) -> None:
        self.assertEqual(
            resolve_background_layers(mode="open", scenario_seed=7),
            (False, False, False),
        )
        self.assertEqual(
            resolve_background_layers(mode="walls", scenario_seed=0),
            (True, True, True),
        )
        combos = {
            resolve_background_layers(mode="random", scenario_seed=seed)
            for seed in range(8)
        }
        self.assertEqual(len(combos), 8)
        self.assertFalse(
            resolve_background_structures(mode="random", scenario_seed=0)
        )
        self.assertTrue(
            resolve_background_structures(mode="random", scenario_seed=5)
        )
        self.assertEqual(background_layers_label((False, False, False)), "open")
        self.assertEqual(
            background_layers_label((True, False, True)),
            "walls+props",
        )
        self.assertEqual(
            background_layers_label((True, True, True)),
            "walls+buildings+props",
        )
        with self.assertRaises(ValueError):
            resolve_background_layers(mode="fog", scenario_seed=0)

    def test_default_town05_lane_matches_original_street_coordinates(self) -> None:
        lane = DEFAULT_TOWN05_LANE

        # White-line start, curb end, and ego spawn must match legacy geometry.
        self.assertAlmostEqual(lane.to_world_xy(0.0, -1.5)[0], 187.0)
        self.assertAlmostEqual(lane.to_world_xy(0.0, -1.5)[1], -94.0)
        self.assertAlmostEqual(lane.to_world_xy(188.0, 1.5)[0], 184.0)
        self.assertAlmostEqual(lane.to_world_xy(188.0, 1.5)[1], 94.0)
        spawn_x, spawn_y = lane.to_world_xy(
            lane.approach_start_s,
            lane.approach_lateral_offset_m,
        )
        self.assertAlmostEqual(spawn_x, 190.0)
        self.assertAlmostEqual(spawn_y, -102.0)

    def test_lane_projection_and_overshoot_are_rotation_invariant(self) -> None:
        local_ego_corners = (
            (48.0, -1.0),
            (52.0, -1.0),
            (48.0, 1.8),
            (52.0, 1.8),
        )
        overshoots: list[float] = []
        for yaw in (0.0, 37.5, 90.0, 180.0, -90.0):
            lane = ParkingLane(
                name=f"lane_{yaw}",
                map_name="Town05_Opt",
                origin_x=12.5,
                origin_y=-34.0,
                origin_z=0.5,
                length_m=100.0,
                width_m=3.0,
                yaw_degrees=yaw,
            )
            world_corners = [lane.to_world_xy(s, l) for s, l in local_ego_corners]
            recovered = [lane.to_local_xy(x, y) for x, y in world_corners]
            for (s0, l0), (s1, l1) in zip(local_ego_corners, recovered):
                self.assertAlmostEqual(s0, s1, places=6)
                self.assertAlmostEqual(l0, l1, places=6)
            s_min, s_max, l_min, l_max = lane.gap_local_bounds(
                gap_center_s=50.0,
                gap_length_m=8.0,
                margin_m=0.0,
            )
            overshoots.append(
                box_overshoot_distance(
                    points_xy=recovered,
                    x_min=s_min,
                    x_max=s_max,
                    y_min=l_min,
                    y_max=l_max,
                )
            )
        for value in overshoots:
            self.assertAlmostEqual(value, 0.3, places=6)

    def test_select_lane_is_independent_of_background_randomization(self) -> None:
        lane_a = DEFAULT_TOWN05_LANE
        lane_b = ParkingLane(
            name="town05_west_alt",
            map_name="Town05_Opt",
            origin_x=-50.0,
            origin_y=10.0,
            origin_z=0.0,
            length_m=80.0,
            width_m=3.0,
            yaw_degrees=180.0,
        )
        pairs = {
            (
                select_lane(lanes=(lane_a, lane_b), scenario_seed=seed).name,
                resolve_background_layers(mode="random", scenario_seed=seed),
            )
            for seed in range(16)
        }
        self.assertEqual(len(pairs), 16)

    def test_resolve_lanes_and_config_json_serialization(self) -> None:
        all_t5 = resolve_lanes(map_name="Town05_Opt", lane_names="all")
        train_t5 = resolve_lanes(map_name="Town05_Opt", lane_names="town05_train")
        default_train_t5 = resolve_train_lanes(map_name="Town05_Opt", lane_names=None)
        val_t5 = resolve_lanes(map_name="Town05_Opt", lane_names="town05_val")
        test_t3 = resolve_lanes(map_name="Town03_Opt", lane_names="town03_test")

        self.assertEqual(len(all_t5), 10)
        self.assertEqual(len(train_t5), 8)
        self.assertEqual(default_train_t5, train_t5)
        self.assertEqual(len(val_t5), 1)
        self.assertTrue(set(train_t5).isdisjoint(set(val_t5)))
        self.assertNotIn(DEFAULT_TOWN05_LANE, train_t5)
        self.assertEqual(len(test_t3), 3)
        self.assertEqual(
            resolve_lanes(map_name="Town05_Opt", lane_names="town05_east_main"),
            (DEFAULT_TOWN05_LANE,),
        )
        with self.assertRaises(ValueError):
            resolve_lanes(map_name="Town05_Opt", lane_names="nonexistent")
        with self.assertRaises(ValueError):
            resolve_lanes(map_name="Town03_Opt", lane_names="town05_east_main")

        serialized = json.dumps(asdict(ParkingEnvConfig()))
        self.assertIn("town05_east_main", serialized)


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

    def test_approaching_gap_strictly_beats_standing_still_even_without_success(
        self,
    ) -> None:
        # Even before discovering the terminal +100 success, moving into the gap
        # must have strictly higher discounted value than sitting idle at start.
        idle_undisc, idle_disc, _ = _rollout_returns(
            [(8.0, 0.0)] * 401,
            config=self.config,
        )
        approach = [(8.0 - 0.4 * step, 0.0) for step in range(21)]
        near_goal_poses = approach + [(0.2, 2.0)] * 380
        near_undisc, near_disc, near_steps = _rollout_returns(
            near_goal_poses,
            config=self.config,
        )

        self.assertGreater(near_disc, idle_disc + 15.0)
        self.assertGreater(near_undisc, idle_undisc)
        # Never pays a positive reward for sitting near the gap without success.
        self.assertLess(near_steps[-1], 0.0)

    def test_surviving_far_from_gap_is_still_better_than_crashing(self) -> None:
        _, far_idle_disc, _ = _rollout_returns(
            [(180.0, 0.0)] * 1201,
            config=self.config,
        )
        _, crash_disc, _ = _rollout_returns(
            [(180.0, 0.0), (180.0, 0.0)],
            config=self.config,
            collision=True,
        )

        self.assertGreater(far_idle_disc, crash_disc + 30.0)

    def test_box_overshoot_is_zero_only_when_all_points_are_inside(self) -> None:
        inside = box_overshoot_distance(
            points_xy=((184.5, -2.0), (186.5, -2.0), (184.5, 2.0), (186.5, 2.0)),
            x_min=184.15,
            x_max=186.85,
            y_min=-3.0,
            y_max=3.0,
        )
        half_outside = box_overshoot_distance(
            points_xy=((185.0, -1.0), (186.0, -1.0), (188.85, 1.0), (188.85, -1.0)),
            x_min=184.15,
            x_max=186.85,
            y_min=-3.0,
            y_max=3.0,
        )

        self.assertEqual(inside, 0.0)
        self.assertAlmostEqual(half_outside, 2.0)

    def test_entry_curve_is_strictly_monotonic_from_road_to_aligned_bay(
        self,
    ) -> None:
        stages = (
            (3.4, 0.0),   # straight on the road beside the gap
            (2.0, 30.0),  # turning right to enter the bay
            (0.8, 35.0),  # halfway into the bay
            (0.3, 15.0),  # straightening inside the bay
            (0.0, 2.0),   # aligned inside the parking rectangle
        )
        poses = [
            pose_penalty(distance_m=d, yaw_error_degrees=y, config=self.config)
            for d, y in stages
        ]
        potentials = [
            parking_potential(distance_m=d, yaw_error_degrees=y, config=self.config)
            for d, y in stages
        ]

        for earlier, later in zip(poses, poses[1:]):
            self.assertGreater(later, earlier)
        for earlier, later in zip(potentials, potentials[1:]):
            self.assertGreater(later, earlier)

        # Crooked 50-deg pose inside the bay is strictly worse than straightening.
        crooked_pose = pose_penalty(
            distance_m=0.8,
            yaw_error_degrees=50.0,
            config=self.config,
        )
        self.assertLess(crooked_pose, poses[3] - 0.03)

    def test_standstill_brake_penalty_creates_gradient_only_when_stopped_outside_gap(
        self,
    ) -> None:
        high_brake = standstill_brake_penalty(
            requested_brake=0.88,
            speed_mps=0.0,
            inside_goal=False,
            config=self.config,
        )
        mid_brake = standstill_brake_penalty(
            requested_brake=0.40,
            speed_mps=0.0,
            inside_goal=False,
            config=self.config,
        )
        no_brake = standstill_brake_penalty(
            requested_brake=0.0,
            speed_mps=0.0,
            inside_goal=False,
            config=self.config,
        )
        moving_brake = standstill_brake_penalty(
            requested_brake=0.88,
            speed_mps=0.5,
            inside_goal=False,
            config=self.config,
        )
        inside_gap_brake = standstill_brake_penalty(
            requested_brake=0.88,
            speed_mps=0.0,
            inside_goal=True,
            config=self.config,
        )

        self.assertLess(high_brake, mid_brake)
        self.assertLess(mid_brake, no_brake)
        self.assertAlmostEqual(no_brake, -self.config.standstill_penalty)
        self.assertEqual(moving_brake, 0.0)
        self.assertEqual(inside_gap_brake, 0.0)

    def test_hold_reward_applies_only_while_holding_before_termination(self) -> None:
        potential = parking_potential(
            distance_m=0.0,
            yaw_error_degrees=0.0,
            config=self.config,
        )
        _, hold_components, _ = compute_step_reward(
            previous_potential=potential,
            current_potential=potential,
            holding_goal=True,
            terminated=False,
            success=False,
            collision=False,
            config=self.config,
        )
        _, terminal_components, _ = compute_step_reward(
            previous_potential=potential,
            current_potential=0.0,
            holding_goal=True,
            terminated=True,
            success=True,
            collision=False,
            config=self.config,
        )

        self.assertAlmostEqual(
            hold_components["hold"],
            self.config.hold_step_reward,
        )
        self.assertEqual(terminal_components["hold"], 0.0)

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
