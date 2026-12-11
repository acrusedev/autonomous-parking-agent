"""Shared SAC configuration, callbacks and experiment metadata."""

from __future__ import annotations

from copy import deepcopy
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


THROTTLE_ACTION_INDEX = 0
BRAKE_ACTION_INDEX = 1
INITIAL_THROTTLE_LOGIT_BIAS = 0.3
INITIAL_BRAKE_LOGIT_BIAS = -1.5
SAC_TARGET_ENTROPY = -3.0


def build_sac(
    env: gym.Env,
    *,
    seed: int,
    device: str,
    buffer_size: int,
    learning_starts: int,
    batch_size: int,
    gradient_steps: int = 1,
    gamma: float = 0.99,
) -> SAC:
    """Build the project's reproducible baseline SAC configuration."""
    model = SAC(
        "MultiInputPolicy",
        env,
        learning_rate=3e-4,
        buffer_size=buffer_size,
        learning_starts=learning_starts,
        batch_size=batch_size,
        tau=0.005,
        gamma=gamma,
        train_freq=(1, "step"),
        gradient_steps=gradient_steps,
        ent_coef="auto",
        target_entropy=SAC_TARGET_ENTROPY,
        policy_kwargs={
            "features_extractor_class": ParkingFeaturesExtractor,
            "features_extractor_kwargs": {"features_dim": 128},
            "net_arch": [256, 256],
        },
        seed=seed,
        device=device,
        verbose=1,
    )
    # SB3 maps tanh(0)=0 to brake=0.5 in [0, 1]; bias brake below the adapter
    # deadzone and nudge throttle slightly forward so early episodes reach the
    # parking gap instead of jittering in place under direction-switch braking.
    mu_layer = model.actor.mu
    if (
        isinstance(mu_layer, torch.nn.Linear)
        and mu_layer.bias is not None
        and mu_layer.bias.numel() > BRAKE_ACTION_INDEX
    ):
        with torch.no_grad():
            mu_layer.bias[THROTTLE_ACTION_INDEX] = INITIAL_THROTTLE_LOGIT_BIAS
            mu_layer.bias[BRAKE_ACTION_INDEX] = INITIAL_BRAKE_LOGIT_BIAS
    return model


def warmup_replay_buffer(model: SAC, steps: int) -> int:
    """Populate an empty replay buffer with policy rollouts before resuming.

    When resuming from a checkpoint without a replay buffer (for example after
    updating reward shaping or curriculum parameters), running gradient updates
    on a handful of transitions rapidly corrupts the critic. Collecting initial
    trajectories with the loaded policy avoids both stale-reward poisoning and
    tiny-buffer overfitting.
    """
    if steps < 0:
        raise ValueError("steps must be non-negative")
    if steps == 0:
        return 0
    vec_env = model.get_env()
    if vec_env is None or model.replay_buffer is None:
        raise RuntimeError(
            "SAC model requires an attached environment and replay buffer"
        )
    obs = vec_env.reset()
    collected = 0
    while collected < steps:
        actions, _ = model.predict(obs, deterministic=False)
        next_obs, rewards, dones, infos = vec_env.step(actions)
        stored_next_obs = deepcopy(next_obs)
        for index, done in enumerate(dones):
            terminal_obs = infos[index].get("terminal_observation")
            if done and terminal_obs is not None:
                if isinstance(stored_next_obs, dict):
                    for key in stored_next_obs:
                        stored_next_obs[key][index] = terminal_obs[key]
                else:
                    stored_next_obs[index] = terminal_obs
        scaled_actions = model.policy.scale_action(actions)
        model.replay_buffer.add(
            obs,
            stored_next_obs,
            scaled_actions,
            rewards,
            dones,
            infos,
        )
        obs = next_obs
        collected += vec_env.num_envs
    return collected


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


def new_run_directory(
    root: Path,
    seed: int,
    *,
    prefix: str = "sac",
) -> Path:
    """Create a unique run directory without overwriting an experiment."""
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    candidate = root / f"{prefix}-{timestamp}-seed{seed}"
    suffix = 1
    while candidate.exists():
        candidate = root / f"{prefix}-{timestamp}-seed{seed}-{suffix}"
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
