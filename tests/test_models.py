"""Tests for the SAC feature extractor without a CARLA server."""

import unittest

from gymnasium import spaces
import numpy as np
import torch

from autonomous_parking_agent.models import ParkingFeaturesExtractor


def observation_space() -> spaces.Dict:
    return spaces.Dict(
        {
            "parking": spaces.Box(0.0, 1.0, shape=(8,), dtype=np.float32),
            "lidar": spaces.Box(0.0, 1.0, shape=(4, 72), dtype=np.float32),
            "telemetry": spaces.Box(-1.0, 1.0, shape=(3,), dtype=np.float32),
            "last_action": spaces.Box(
                np.asarray((-1.0, 0.0, -1.0), dtype=np.float32),
                np.ones(3, dtype=np.float32),
                dtype=np.float32,
            ),
            "adapter": spaces.Box(-1.0, 1.0, shape=(6,), dtype=np.float32),
        }
    )


class ParkingFeaturesExtractorTests(unittest.TestCase):
    def test_encodes_batched_dictionary_observation(self) -> None:
        space = observation_space()
        extractor = ParkingFeaturesExtractor(space, features_dim=64)
        batch = {
            key: torch.as_tensor(
                np.stack((subspace.sample(), subspace.sample()))
            )
            for key, subspace in space.spaces.items()
        }

        features = extractor(batch)

        self.assertEqual(features.shape, (2, 64))
        self.assertTrue(torch.isfinite(features).all())

    def test_encodes_optional_diagnostic_goal_block(self) -> None:
        space = observation_space()
        space.spaces["diagnostic_goal"] = spaces.Box(
            -1.0,
            1.0,
            shape=(4,),
            dtype=np.float32,
        )
        extractor = ParkingFeaturesExtractor(space, features_dim=64)
        batch = {
            key: torch.as_tensor(
                np.stack((subspace.sample(), subspace.sample()))
            )
            for key, subspace in space.spaces.items()
        }

        features = extractor(batch)

        self.assertEqual(features.shape, (2, 64))
        self.assertTrue(torch.isfinite(features).all())

    def test_rejects_missing_observation_block(self) -> None:
        space = observation_space()
        del space.spaces["lidar"]

        with self.assertRaises(ValueError):
            ParkingFeaturesExtractor(space)


if __name__ == "__main__":
    unittest.main()
