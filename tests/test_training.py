"""Smoke-test the SAC configuration without CARLA."""

from pathlib import Path
import tempfile
import unittest

import gymnasium as gym
import numpy as np
from stable_baselines3.common.callbacks import CallbackList
from stable_baselines3.common.monitor import Monitor

from autonomous_parking_agent.control import ControlConfig
from autonomous_parking_agent.train import (
    MONITOR_INFO_KEYWORDS,
    _build_callbacks,
    _build_parser,
)
from autonomous_parking_agent.training import build_sac, warmup_replay_buffer
from autonomous_parking_agent.world_generator import resolve_lanes, resolve_train_lanes
from test_models import observation_space


class _NumericParkingEnv(gym.Env):
    def __init__(self) -> None:
        self.observation_space = observation_space()
        self.action_space = gym.spaces.Box(
            np.asarray((-1.0, 0.0, -1.0), dtype=np.float32),
            np.ones(3, dtype=np.float32),
            dtype=np.float32,
        )
        self._steps = 0

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        self._steps = 0
        return self.observation_space.sample(), {}

    def step(self, action):
        self._steps += 1
        return (
            self.observation_space.sample(),
            0.0,
            self._steps >= 4,
            False,
            {
                "success": self._steps >= 4,
                "collision": False,
                "lane": "town05_east_south",
                "background": "walls+props",
                "scenario_seed": 12345,
            },
        )


class TrainingTests(unittest.TestCase):
    def test_training_cli_disables_rendering_by_default(self) -> None:
        parser = _build_parser()

        defaults = parser.parse_args([])
        self.assertFalse(defaults.render)
        self.assertFalse(defaults.diagnostic_goal_obs)
        self.assertAlmostEqual(defaults.gap_extra, 2.0)
        self.assertEqual(defaults.map, "Town05_Opt")
        self.assertIsNone(defaults.lanes)
        self.assertEqual(defaults.background, "random")
        self.assertAlmostEqual(defaults.obstacle_lateral_jitter, 0.0)
        self.assertAlmostEqual(defaults.obstacle_yaw_jitter, 0.0)
        self.assertAlmostEqual(defaults.ego_lateral_jitter, 0.0)
        self.assertAlmostEqual(defaults.ego_yaw_jitter, 0.0)
        self.assertAlmostEqual(defaults.parking_margin, 0.15)
        self.assertAlmostEqual(defaults.success_angle, 5.0)
        self.assertAlmostEqual(defaults.success_hold, 1.0)
        self.assertEqual(defaults.gradient_steps, 1)
        self.assertEqual(defaults.resume_warmup_steps, 3_000)
        self.assertIsNone(defaults.approach_min)
        self.assertIsNone(defaults.approach_max)
        self.assertAlmostEqual(defaults.episode_seconds, 120.0)

        custom = parser.parse_args(
            [
                "--render",
                "--diagnostic-goal-obs",
                "--gap-extra",
                "8",
                "--map",
                "Town05_Opt",
                "--lanes",
                "town05_east_main",
                "--background",
                "open",
                "--obstacle-lateral-jitter",
                "0.15",
                "--obstacle-yaw-jitter",
                "3.0",
                "--ego-lateral-jitter",
                "0.3",
                "--ego-yaw-jitter",
                "4.0",
                "--parking-margin",
                "0.0",
                "--success-angle",
                "10",
                "--success-hold",
                "0.5",
                "--gradient-steps",
                "2",
                "--approach-min",
                "3",
                "--approach-max",
                "12",
                "--episode-seconds",
                "40",
            ]
        )
        self.assertTrue(custom.render)
        self.assertTrue(custom.diagnostic_goal_obs)
        self.assertAlmostEqual(custom.gap_extra, 8.0)
        self.assertEqual(custom.map, "Town05_Opt")
        self.assertEqual(custom.lanes, "town05_east_main")
        self.assertEqual(custom.background, "open")
        self.assertAlmostEqual(custom.obstacle_lateral_jitter, 0.15)
        self.assertAlmostEqual(custom.obstacle_yaw_jitter, 3.0)
        self.assertAlmostEqual(custom.ego_lateral_jitter, 0.3)
        self.assertAlmostEqual(custom.ego_yaw_jitter, 4.0)
        self.assertAlmostEqual(custom.parking_margin, 0.0)
        self.assertAlmostEqual(custom.success_angle, 10.0)
        self.assertAlmostEqual(custom.success_hold, 0.5)
        self.assertEqual(custom.gradient_steps, 2)
        self.assertAlmostEqual(custom.approach_min, 3.0)
        self.assertAlmostEqual(custom.approach_max, 12.0)
        self.assertAlmostEqual(custom.episode_seconds, 40.0)
        self.assertFalse(parser.parse_args(["--no-render"]).render)

    def test_training_callbacks_use_supported_container(self) -> None:
        callbacks = _build_callbacks(
            run_directory=Path("runs/test"),
            checkpoint_freq=10,
        )

        self.assertIsInstance(callbacks, CallbackList)
        self.assertEqual(len(callbacks.callbacks), 2)

    def test_initial_sac_policy_starts_with_brake_below_deadzone(self) -> None:
        env = _NumericParkingEnv()
        model = build_sac(
            env,
            seed=7,
            device="cpu",
            buffer_size=32,
            learning_starts=1,
            batch_size=2,
        )

        action, _ = model.predict(
            env.observation_space.sample(),
            deterministic=True,
        )

        self.assertGreater(float(action[0]), 0.0)
        self.assertLess(float(action[1]), ControlConfig().brake_deadzone)
        self.assertAlmostEqual(float(model.target_entropy), -3.0)

    def test_warmup_replay_buffer_collects_scaled_policy_transitions(self) -> None:
        env = _NumericParkingEnv()
        model = build_sac(
            env,
            seed=7,
            device="cpu",
            buffer_size=32,
            learning_starts=0,
            batch_size=4,
        )

        collected = warmup_replay_buffer(model, 6)

        self.assertEqual(collected, 6)
        self.assertEqual(model.replay_buffer.size(), 6)
        stored_actions = model.replay_buffer.actions[:6, 0]
        self.assertTrue(np.all(stored_actions >= -1.0))
        self.assertTrue(np.all(stored_actions <= 1.0))
        model.learn(total_timesteps=2, reset_num_timesteps=False)

    def test_sac_collects_and_updates_on_numeric_observations(self) -> None:
        env = _NumericParkingEnv()
        model = build_sac(
            env,
            seed=7,
            device="cpu",
            buffer_size=32,
            learning_starts=1,
            batch_size=2,
        )

        model.learn(total_timesteps=4)
        action, _ = model.predict(env.observation_space.sample())

        self.assertEqual(action.shape, (3,))
        self.assertTrue(env.action_space.contains(action))

    def test_monitor_logs_lane_background_and_scenario_seed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "monitor.csv"
            env = Monitor(
                _NumericParkingEnv(),
                filename=str(csv_path),
                info_keywords=MONITOR_INFO_KEYWORDS,
            )
            env.reset()
            for _ in range(4):
                _, _, terminated, _, _ = env.step(np.zeros(3, dtype=np.float32))
            self.assertTrue(terminated)
            env.close()

            lines = csv_path.read_text(encoding="utf-8").splitlines()
            self.assertIn("lane,background,scenario_seed", lines[1])
            self.assertIn("town05_east_south,walls+props,12345", lines[2])

    def test_default_train_lanes_never_leak_town05_validation(self) -> None:
        parser = _build_parser()
        defaults = parser.parse_args([])
        selected = resolve_train_lanes(
            map_name=defaults.map,
            lane_names=defaults.lanes,
        )
        validation = resolve_lanes(map_name="Town05_Opt", lane_names="town05_val")
        self.assertTrue(set(selected).isdisjoint(set(validation)))
        self.assertEqual(
            selected,
            resolve_lanes(map_name="Town05_Opt", lane_names="town05_train"),
        )


if __name__ == "__main__":
    unittest.main()
