"""Evaluate a frozen SAC model on deterministic CARLA scenario seeds."""

from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
from typing import Any

import numpy as np
from stable_baselines3 import SAC

from autonomous_parking_agent.parking_env import ParkingEnv, ParkingEnvConfig


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000)
    parser.add_argument("--episodes", type=int, default=20)
    parser.add_argument("--seed-start", type=int, default=1_000_000)
    parser.add_argument("--device", default="auto")
    parser.add_argument(
        "--render",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Enable CARLA viewport rendering during evaluation (use --no-render for faster headless runs)",
    )
    parser.add_argument(
        "--approach-min",
        type=float,
        default=None,
        help="Minimum start distance (meters) behind the parking gap",
    )
    parser.add_argument(
        "--approach-max",
        type=float,
        default=None,
        help="Maximum start distance (meters) behind the parking gap",
    )
    parser.add_argument(
        "--gap-extra",
        type=float,
        default=2.0,
        help="Extra gap length beyond ego length in meters (default: 2.0)",
    )
    parser.add_argument(
        "--parking-margin",
        type=float,
        default=0.15,
        help="Required inward margin inside the parking rectangle in meters (default: 0.15)",
    )
    parser.add_argument(
        "--success-angle",
        type=float,
        default=5.0,
        help="Maximum heading error in degrees for parking success (default: 5.0)",
    )
    parser.add_argument(
        "--success-hold",
        type=float,
        default=1.0,
        help="Seconds ego must stay stopped inside the parking box for success (default: 1.0)",
    )
    parser.add_argument(
        "--episode-seconds",
        type=float,
        default=120.0,
        help="Maximum simulated episode duration in seconds",
    )
    parser.add_argument(
        "--diagnostic-goal-obs",
        action="store_true",
        help="DIAGNOSTIC ONLY: evaluate a model trained with --diagnostic-goal-obs",
    )
    parser.add_argument("--follow", action="store_true")
    parser.add_argument("--lidar-preview", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.episodes <= 0:
        parser.error("--episodes must be positive")
    try:
        config = ParkingEnvConfig(
            episode_seconds=args.episode_seconds,
            parking_margin_m=args.parking_margin,
            success_angle_degrees=args.success_angle,
            success_hold_seconds=args.success_hold,
            gap_extra_length_m=args.gap_extra,
            approach_distance_min_m=args.approach_min,
            approach_distance_max_m=args.approach_max,
            diagnostic_goal_observation=args.diagnostic_goal_obs,
        )
    except ValueError as error:
        parser.error(str(error))

    output = args.output or (
        args.model.parent
        / f"evaluation-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
    )
    env: ParkingEnv | None = None
    records: list[dict[str, Any]] = []
    try:
        env = ParkingEnv(
            host=args.host,
            port=args.port,
            config=config,
            no_rendering_mode=not args.render,
        )
        model = SAC.load(args.model, env=env, device=args.device)
        for episode in range(args.episodes):
            requested_seed = args.seed_start + episode
            observation, reset_info = env.reset(seed=requested_seed)
            if args.lidar_preview and episode == 0:
                env.enable_lidar_preview()
            if args.follow:
                env.update_spectator()
            total_reward = 0.0
            for step in range(env.config.max_episode_steps):
                action, _ = model.predict(observation, deterministic=True)
                observation, reward, terminated, truncated, info = env.step(
                    np.asarray(action, dtype=np.float32)
                )
                total_reward += reward
                if args.follow:
                    env.update_spectator()
                if args.lidar_preview and not env.update_lidar_preview():
                    raise KeyboardInterrupt
                if terminated or truncated:
                    outcome = (
                        "success"
                        if info["success"]
                        else "collision"
                        if info["collision"]
                        else "time_limit"
                    )
                    record = {
                        "episode": episode,
                        "requested_seed": requested_seed,
                        "scenario_seed": reset_info["scenario_seed"],
                        "outcome": outcome,
                        "steps": step + 1,
                        "return": total_reward,
                    }
                    records.append(record)
                    print(
                        f"episode={episode + 1}/{args.episodes} "
                        f"outcome={outcome} steps={step + 1} "
                        f"return={total_reward:+.3f}",
                        flush=True,
                    )
                    break
    except KeyboardInterrupt:
        print("Evaluation interrupted; writing partial results.", flush=True)
    finally:
        if env is not None:
            env.close()

    summary = _summarize(records)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(
            {
                "model": str(args.model),
                "experiment_mode": (
                    "diagnostic_goal"
                    if config.diagnostic_goal_observation
                    else "sensor_only"
                ),
                "summary": summary,
                "episodes": records,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Evaluation results: {output.resolve()}", flush=True)


def _summarize(records: list[dict[str, Any]]) -> dict[str, Any]:
    count = len(records)
    outcomes = {
        name: sum(record["outcome"] == name for record in records)
        for name in ("success", "collision", "time_limit")
    }
    return {
        "episodes": count,
        **outcomes,
        "success_rate": outcomes["success"] / count if count else None,
        "collision_rate": outcomes["collision"] / count if count else None,
        "mean_return": (
            sum(record["return"] for record in records) / count
            if count
            else None
        ),
    }


if __name__ == "__main__":
    main()
