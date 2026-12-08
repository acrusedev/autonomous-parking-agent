"""Tests for the random diagnostic policy without a CARLA server."""

import unittest

import numpy as np

from autonomous_parking_agent.random_agent import sample_action


class RandomAgentTests(unittest.TestCase):
    def test_sampled_actions_respect_contract_and_pedal_priority(self) -> None:
        random = np.random.default_rng(42)

        for _ in range(1_000):
            action = sample_action(random)
            self.assertEqual(action.dtype, np.float32)
            self.assertGreaterEqual(action[0], -1.0)
            self.assertLessEqual(action[0], 1.0)
            self.assertGreaterEqual(action[1], 0.0)
            self.assertLessEqual(action[1], 1.0)
            self.assertGreaterEqual(action[2], -1.0)
            self.assertLessEqual(action[2], 1.0)
            if action[1] > 0.0:
                self.assertEqual(action[0], 0.0)


if __name__ == "__main__":
    unittest.main()
