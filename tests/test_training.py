"""Smoke-test the SAC configuration without CARLA."""

from pathlib import Path
import unittest

import gymnasium as gym
import numpy as np
from stable_baselines3.common.callbacks import CallbackList

from autonomous_parking_agent.train import _build_callbacks, _build_parser
from autonomous_parking_agent.training import build_sac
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
            {},
        )


class TrainingTests(unittest.TestCase):
    def test_training_cli_disables_rendering_by_default(self) -> None:
        parser = _build_parser()

        self.assertFalse(parser.parse_args([]).render)
        self.assertTrue(parser.parse_args(["--render"]).render)
        self.assertFalse(parser.parse_args(["--no-render"]).render)

    def test_training_callbacks_use_supported_container(self) -> None:
        callbacks = _build_callbacks(
            run_directory=Path("runs/test"),
            checkpoint_freq=10,
        )

        self.assertIsInstance(callbacks, CallbackList)
        self.assertEqual(len(callbacks.callbacks), 2)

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


if __name__ == "__main__":
    unittest.main()
