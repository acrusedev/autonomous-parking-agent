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
COMPACT_OBSERVATION_KEYS = (
    "parking",
    "telemetry",
    "last_action",
    "adapter",
)
DIAGNOSTIC_OBSERVATION_KEY = "diagnostic_goal"


class ParkingFeaturesExtractor(BaseFeaturesExtractor):
    """Encode 360-degree LiDAR with circular 1D CNN and compact vectors with MLP."""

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

        lidar_space = observation_space["lidar"]
        if len(lidar_space.shape) != 2:
            raise ValueError(
                f"Expected 2D LiDAR grid (bands, sectors), got {lidar_space.shape}"
            )
        lidar_channels, lidar_sectors = lidar_space.shape

        compact_keys = list(COMPACT_OBSERVATION_KEYS)
        if DIAGNOSTIC_OBSERVATION_KEY in observation_space.spaces:
            compact_keys.append(DIAGNOSTIC_OBSERVATION_KEY)
        self._compact_keys = tuple(compact_keys)
        compact_dim = sum(
            gym.spaces.utils.flatdim(observation_space[key])
            for key in self._compact_keys
        )

        super().__init__(observation_space, features_dim)
        self.lidar_conv = nn.Sequential(
            nn.Conv1d(
                lidar_channels,
                16,
                kernel_size=5,
                stride=2,
                padding=2,
                padding_mode="circular",
            ),
            nn.ReLU(),
            nn.Conv1d(
                16,
                32,
                kernel_size=5,
                stride=2,
                padding=2,
                padding_mode="circular",
            ),
            nn.ReLU(),
            nn.Conv1d(
                32,
                32,
                kernel_size=3,
                stride=2,
                padding=1,
                padding_mode="circular",
            ),
            nn.ReLU(),
            nn.Flatten(),
        )
        with torch.no_grad():
            dummy_lidar = torch.zeros(1, lidar_channels, lidar_sectors)
            lidar_flat_dim = self.lidar_conv(dummy_lidar).shape[1]

        self.lidar_head = nn.Sequential(
            nn.Linear(lidar_flat_dim, 64),
            nn.LayerNorm(64),
            nn.ReLU(),
        )
        self.state_encoder = nn.Sequential(
            nn.Linear(compact_dim, 64),
            nn.LayerNorm(64),
            nn.ReLU(),
            nn.Linear(64, 64),
            nn.LayerNorm(64),
            nn.ReLU(),
        )
        self.fusion = nn.Sequential(
            nn.Linear(128, features_dim),
            nn.LayerNorm(features_dim),
            nn.ReLU(),
        )

    def forward(
        self,
        observations: dict[str, torch.Tensor],
    ) -> torch.Tensor:
        lidar_features = self.lidar_head(
            self.lidar_conv(observations["lidar"].float())
        )
        compact = torch.cat(
            [
                observations[key].float().flatten(start_dim=1)
                for key in self._compact_keys
            ],
            dim=1,
        )
        state_features = self.state_encoder(compact)
        return self.fusion(torch.cat((lidar_features, state_features), dim=1))
