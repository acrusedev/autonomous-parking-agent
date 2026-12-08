"""Shared SAC configuration, callbacks and experiment metadata."""

from __future__ import annotations

from dataclasses import asdict
from datetime import datetime
import json
from pathlib import Path
import platform
import subprocess
import sys
from typing import Any

import gymnasium as gym
import numpy as np
import stable_baselines3
from stable_baselines3 import SAC
from stable_baselines3.common.callbacks import BaseCallback
import torch

from autonomous_parking_agent.models import ParkingFeaturesExtractor
from autonomous_parking_agent.parking_env import ParkingEnv, ParkingEnvConfig


def build_sac(
    env: gym.Env,
    *,
    seed: int,
    device: str,
    buffer_size: int,
    learning_starts: int,
    batch_size: int,
    gamma: float = 0.9967,
) -> SAC:
    """Build the project's reproducible baseline SAC configuration."""
    return SAC(
        "MultiInputPolicy",
        env,
        learning_rate=3e-4,
        buffer_size=buffer_size,
        learning_starts=learning_starts,
        batch_size=batch_size,
        tau=0.005,
        gamma=gamma,
        train_freq=(1, "step"),
        gradient_steps=1,
        ent_coef="auto",
        policy_kwargs={
            "features_extractor_class": ParkingFeaturesExtractor,
            "features_extractor_kwargs": {"features_dim": 128},
            "net_arch": [256, 256],
        },
        seed=seed,
        device=device,
        verbose=1,
    )


class ParkingMetricsCallback(BaseCallback):
    """Write reward components and episode outcomes to the SB3 logger."""

    def _on_step(self) -> bool:
        infos = self.locals.get("infos", ())
        for info in infos:
            for name, value in info.get("reward_components", {}).items():
                self.logger.record_mean(f"reward/{name}", float(value))
            if info.get("success"):
                self.logger.record("outcome/success", 1)
            if info.get("collision"):
                self.logger.record("outcome/collision", 1)
        return True


def new_run_directory(root: Path, seed: int) -> Path:
    """Create a unique run directory without overwriting an experiment."""
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    candidate = root / f"sac-{timestamp}-seed{seed}"
    suffix = 1
    while candidate.exists():
        candidate = root / f"sac-{timestamp}-seed{seed}-{suffix}"
        suffix += 1
    candidate.mkdir(parents=True)
    return candidate


def write_run_metadata(
    path: Path,
    *,
    arguments: dict[str, Any],
    env: ParkingEnv,
    config: ParkingEnvConfig,
) -> None:
    """Persist enough runtime information to interpret a checkpoint."""
    metadata = {
        "arguments": arguments,
        "environment_config": asdict(config),
        "runtime": env.runtime_info,
        "versions": {
            "python": sys.version,
            "platform": platform.platform(),
            "numpy": np.__version__,
            "torch": torch.__version__,
            "torch_cuda_build": torch.version.cuda,
            "torch_cuda_available": torch.cuda.is_available(),
            "stable_baselines3": stable_baselines3.__version__,
            "gymnasium": gym.__version__,
        },
        "git": _git_metadata(),
    }
    path.write_text(
        json.dumps(metadata, indent=2, sort_keys=True, default=str),
        encoding="utf-8",
    )


def _git_metadata() -> dict[str, Any]:
    try:
        commit = subprocess.run(
            ("git", "rev-parse", "HEAD"),
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        dirty = bool(
            subprocess.run(
                ("git", "status", "--porcelain"),
                check=True,
                capture_output=True,
                text=True,
            ).stdout
        )
        return {"commit": commit, "dirty": dirty}
    except (OSError, subprocess.CalledProcessError):
        return {"commit": None, "dirty": None}
