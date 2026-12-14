"""Train the baseline SAC parking policy in one CARLA environment."""

from __future__ import annotations

import argparse
from pathlib import Path

from stable_baselines3 import SAC
from stable_baselines3.common.callbacks import CallbackList, CheckpointCallback
from stable_baselines3.common.monitor import Monitor

from autonomous_parking_agent.parking_env import (
    BACKGROUND_MODES,
    ParkingEnv,
    ParkingEnvConfig,
)
from autonomous_parking_agent.training import (
    ParkingMetricsCallback,
    SAC_TARGET_ENTROPY,
    build_sac,
    new_run_directory,
    warmup_replay_buffer,
    write_run_metadata,
)
from autonomous_parking_agent.world_generator import resolve_train_lanes

MONITOR_INFO_KEYWORDS: tuple[str, ...] = (
    "success",
    "collision",
    "lane",
    "background",
    "scenario_seed",
)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--timesteps", type=int, default=100_000)
    parser.add_argument("--run-root", type=Path, default=Path("runs"))
    parser.add_argument("--device", default="auto")
    parser.add_argument(
        "--render",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="Enable CARLA viewport rendering during training (disabled by default for faster ticks and lower VRAM)",
    )
    parser.add_argument(
        "--approach-min",
        type=float,
        default=None,
        help="Minimum curriculum start distance (meters) behind the parking gap",
    )
    parser.add_argument(
        "--approach-max",
        type=float,
        default=None,
        help="Maximum curriculum start distance (meters) behind the parking gap",
    )
    parser.add_argument(
        "--gap-extra",
        type=float,
        default=2.0,
        help="Extra gap length beyond ego length in meters (default: 2.0; increase for wider curriculum stages)",
    )
    parser.add_argument(
        "--map",
        default="Town05_Opt",
        help="CARLA map name to load (default: Town05_Opt)",
    )
    parser.add_argument(
        "--lanes",
        default=None,
        help="Comma-separated parking lane names/presets for --map, or 'all' (default: training split for --map, e.g. town05_train)",
    )
    parser.add_argument(
        "--background",
        choices=BACKGROUND_MODES,
        default="random",
        help="Street-side background layers per episode: random (8 independent Walls/Buildings/Props combinations), walls, or open (default: random)",
    )
    parser.add_argument(
        "--obstacle-lateral-jitter",
        type=float,
        default=0.0,
        help="Max lateral jitter (meters) applied to parked obstacle vehicles within the bay (default: 0.0)",
    )
    parser.add_argument(
        "--obstacle-yaw-jitter",
        type=float,
        default=0.0,
        help="Max yaw jitter (degrees) applied to parked obstacle vehicles (default: 0.0)",
    )
    parser.add_argument(
        "--ego-lateral-jitter",
        type=float,
        default=0.0,
        help="Max lateral spawn jitter (meters) for ego in the driving lane (default: 0.0)",
    )
    parser.add_argument(
        "--ego-yaw-jitter",
        type=float,
        default=0.0,
        help="Max yaw spawn jitter (degrees) for ego (default: 0.0)",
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
        help="DIAGNOSTIC ONLY: include relative goal pose in observations (separate experiment, not final sensor-only policy)",
    )
    parser.add_argument("--buffer-size", type=int, default=50_000)
    parser.add_argument("--learning-starts", type=int, default=5_000)
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument(
        "--gradient-steps",
        type=int,
        default=1,
        help="SAC gradient updates per environment step (default: 1)",
    )
    parser.add_argument("--checkpoint-freq", type=int, default=10_000)
    parser.add_argument(
        "--resume",
        type=Path,
        help="Existing SB3 .zip model to continue in a new run directory",
    )
    parser.add_argument(
        "--replay-buffer",
        type=Path,
        help="Optional .pkl replay buffer used together with --resume",
    )
    parser.add_argument(
        "--resume-warmup-steps",
        type=int,
        default=3_000,
        help="Policy rollout steps to populate a fresh buffer when using --resume without --replay-buffer (default: 3000)",
    )
    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()
    _validate_arguments(parser, args)

    run_prefix = "sac-diag-goal" if args.diagnostic_goal_obs else "sac"
    run_directory = new_run_directory(args.run_root, args.seed, prefix=run_prefix)
    lanes = resolve_train_lanes(map_name=args.map, lane_names=args.lanes)
    config = ParkingEnvConfig(
        episode_seconds=args.episode_seconds,
        parking_margin_m=args.parking_margin,
        success_angle_degrees=args.success_angle,
        success_hold_seconds=args.success_hold,
        gap_extra_length_m=args.gap_extra,
        map_name=args.map,
        lanes=lanes,
        background_mode=args.background,
        obstacle_lateral_jitter_m=args.obstacle_lateral_jitter,
        obstacle_yaw_jitter_degrees=args.obstacle_yaw_jitter,
        ego_lateral_jitter_m=args.ego_lateral_jitter,
        ego_yaw_jitter_degrees=args.ego_yaw_jitter,
        approach_distance_min_m=args.approach_min,
        approach_distance_max_m=args.approach_max,
        diagnostic_goal_observation=args.diagnostic_goal_obs,
    )
    base_env: ParkingEnv | None = None
    monitored_env: Monitor | None = None
    model: SAC | None = None
    completed = False
    try:
        base_env = ParkingEnv(
            host=args.host,
            port=args.port,
            config=config,
            no_rendering_mode=not args.render,
        )
        write_run_metadata(
            run_directory / "run.json",
            arguments=vars(args),
            env=base_env,
            config=config,
        )
        monitored_env = Monitor(
            base_env,
            filename=str(run_directory / "monitor.csv"),
            info_keywords=MONITOR_INFO_KEYWORDS,
        )
        if args.resume is None:
            model = build_sac(
                monitored_env,
                seed=args.seed,
                device=args.device,
                buffer_size=args.buffer_size,
                learning_starts=args.learning_starts,
                batch_size=args.batch_size,
                gradient_steps=args.gradient_steps,
                gamma=config.shaping_gamma,
            )
            reset_num_timesteps = True
        else:
            model = SAC.load(
                args.resume,
                env=monitored_env,
                device=args.device,
            )
            model.gradient_steps = args.gradient_steps
            model.target_entropy = SAC_TARGET_ENTROPY
            if args.replay_buffer is not None:
                model.load_replay_buffer(args.replay_buffer)
            elif args.resume_warmup_steps > 0:
                print(
                    f"Warming up fresh replay buffer with {args.resume_warmup_steps} policy steps...",
                    flush=True,
                )
                warmup_replay_buffer(model, args.resume_warmup_steps)
                print("Replay buffer warmup complete; starting SAC updates.", flush=True)
            reset_num_timesteps = False

        callbacks = _build_callbacks(
            run_directory=run_directory,
            checkpoint_freq=args.checkpoint_freq,
        )
        model.learn(
            total_timesteps=args.timesteps,
            callback=callbacks,
            log_interval=10,
            reset_num_timesteps=reset_num_timesteps,
        )
        model.save(run_directory / "final_model")
        model.save_replay_buffer(run_directory / "final_replay_buffer.pkl")
        completed = True
    except KeyboardInterrupt:
        print("Training interrupted; saving the latest valid checkpoint.", flush=True)
        if model is not None:
            model.save(run_directory / "interrupted_model")
            model.save_replay_buffer(
                run_directory / "interrupted_replay_buffer.pkl"
            )
    finally:
        if monitored_env is not None:
            monitored_env.close()
        elif base_env is not None:
            base_env.close()

    status = "completed" if completed else "interrupted"
    print(f"Training {status}. Artifacts: {run_directory.resolve()}", flush=True)


def _build_callbacks(
    *,
    run_directory: Path,
    checkpoint_freq: int,
) -> CallbackList:
    """Build callbacks using the list required by Stable-Baselines3."""
    return CallbackList(
        [
            CheckpointCallback(
                save_freq=checkpoint_freq,
                save_path=str(run_directory / "checkpoints"),
                name_prefix="parking_sac",
                save_replay_buffer=True,
            ),
            ParkingMetricsCallback(),
        ]
    )


def _validate_arguments(
    parser: argparse.ArgumentParser,
    args: argparse.Namespace,
) -> None:
    positive = {
        "--timesteps": args.timesteps,
        "--buffer-size": args.buffer_size,
        "--batch-size": args.batch_size,
        "--gradient-steps": args.gradient_steps,
        "--checkpoint-freq": args.checkpoint_freq,
    }
    for name, value in positive.items():
        if value <= 0:
            parser.error(f"{name} must be positive")
    if args.learning_starts < 0:
        parser.error("--learning-starts must be non-negative")
    if args.resume_warmup_steps < 0:
        parser.error("--resume-warmup-steps must be non-negative")
    if args.learning_starts >= args.buffer_size:
        parser.error("--learning-starts must be smaller than --buffer-size")
    if args.replay_buffer is not None and args.resume is None:
        parser.error("--replay-buffer requires --resume")
    try:
        lanes = resolve_train_lanes(map_name=args.map, lane_names=args.lanes)
        ParkingEnvConfig(
            episode_seconds=args.episode_seconds,
            parking_margin_m=args.parking_margin,
            success_angle_degrees=args.success_angle,
            success_hold_seconds=args.success_hold,
            gap_extra_length_m=args.gap_extra,
            map_name=args.map,
            lanes=lanes,
            background_mode=args.background,
            obstacle_lateral_jitter_m=args.obstacle_lateral_jitter,
            obstacle_yaw_jitter_degrees=args.obstacle_yaw_jitter,
            ego_lateral_jitter_m=args.ego_lateral_jitter,
            ego_yaw_jitter_degrees=args.ego_yaw_jitter,
            approach_distance_min_m=args.approach_min,
            approach_distance_max_m=args.approach_max,
            diagnostic_goal_observation=args.diagnostic_goal_obs,
        )
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
