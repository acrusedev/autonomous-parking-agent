"""Feature extractor for the numeric multimodal parking observation."""

from __future__ import annotations

import gymnasium as gym
import torch
from torch import nn

from stable_baselines3.common.torch_layers import BaseFeaturesExtractor

OBSERVATION_KEYS = (
    "parking",
    "lidar",
    "telemetry",
    "last_action",
    "adapter",
)


class ParkingFeaturesExtractor(BaseFeaturesExtractor):
    """Flatten normalized sensor blocks and encode them with a compact MLP."""

    def __init__(
        self,
        observation_space: gym.spaces.Dict,
        features_dim: int = 128,
    ) -> None:
        if features_dim <= 0:
            raise ValueError("features_dim must be positive")
        missing = set(OBSERVATION_KEYS) - set(observation_space.spaces)
        if missing:
            raise ValueError(f"Observation space is missing keys: {sorted(missing)}")
        input_dim = sum(
            gym.spaces.utils.flatdim(observation_space[key])
            for key in OBSERVATION_KEYS
        )
        super().__init__(observation_space, features_dim)
        self.network = nn.Sequential(
            nn.Linear(input_dim, 256),
            nn.ReLU(),
            nn.Linear(256, features_dim),
            nn.ReLU(),
        )

    def forward(
        self,
        observations: dict[str, torch.Tensor],
    ) -> torch.Tensor:
        flattened = [
            observations[key].float().flatten(start_dim=1)
            for key in OBSERVATION_KEYS
        ]
        return self.network(torch.cat(flattened, dim=1))
