"""Run random coherent actions in ParkingEnv as an integration diagnostic."""

import argparse

import numpy as np
from numpy.typing import NDArray

from autonomous_parking_agent.parking_env import ParkingEnv


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Move ego with random actions to diagnose ParkingEnv. "
            "This command does not train a policy."
        )
    )
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--episodes", type=int, default=3)
    parser.add_argument(
        "--action-hold",
        type=int,
        default=10,
        help="Policy decisions for which one sampled action is retained",
    )
    parser.add_argument(
        "--log-every",
        type=int,
        default=10,
        help="Print diagnostics every N policy decisions",
    )
    parser.add_argument(
        "--no-follow",
        action="store_true",
        help="Do not move the CARLA spectator behind ego",
    )
    parser.add_argument(
        "--lidar-preview",
        action="store_true",
        help="Show a live 3D preview of raw LiDAR points",
    )
    args = parser.parse_args()
    if args.episodes <= 0:
        parser.error("--episodes must be positive")
    if args.action_hold <= 0:
        parser.error("--action-hold must be positive")
    if args.log_every <= 0:
        parser.error("--log-every must be positive")

    random = np.random.default_rng(args.seed)
    env: ParkingEnv | None = None
    try:
        env = ParkingEnv(host=args.host, port=args.port)
        for episode in range(args.episodes):
            _, reset_info = env.reset(seed=args.seed + episode)
            if args.lidar_preview and episode == 0:
                env.enable_lidar_preview()
            if args.lidar_preview and not env.update_lidar_preview():
                return
            if not args.no_follow:
                env.update_spectator()
            action = np.zeros(3, dtype=np.float32)
            total_reward = 0.0
            print(
                f"episode={episode + 1}/{args.episodes} "
                f"scenario_seed={reset_info['scenario_seed']}",
                flush=True,
            )

            for step in range(env.config.max_episode_steps):
                if step % args.action_hold == 0:
                    action = sample_action(random)
                _, reward, terminated, truncated, info = env.step(action)
                total_reward += reward
                if args.lidar_preview and not env.update_lidar_preview():
                    return
                if not args.no_follow:
                    env.update_spectator()

                if (
                    step % args.log_every == 0
                    or terminated
                    or truncated
                ):
                    executed = info["executed_control"]
                    print(
                        f"step={step + 1:4d} "
                        f"action=({action[0]:+.2f}, {action[1]:.2f}, "
                        f"{action[2]:+.2f}) "
                        f"executed=({executed['throttle']:.2f}, "
                        f"{executed['brake']:.2f}, "
                        f"{executed['steer']:+.2f}) "
                        f"reverse={executed['reverse']} "
                        f"reward={reward:+.3f} total={total_reward:+.3f} "
                        f"phase={info['adapter_phase']}",
                        flush=True,
                    )
                if terminated or truncated:
                    reason = (
                        "success"
                        if info["success"]
                        else "collision"
                        if info["collision"]
                        else "time_limit"
                    )
                    print(
                        f"episode_end={reason} "
                        f"steps={step + 1} total_reward={total_reward:+.3f}",
                        flush=True,
                    )
                    break
    except KeyboardInterrupt:
        print("Interrupted by user.", flush=True)
    finally:
        if env is not None:
            env.close()


def sample_action(random: np.random.Generator) -> NDArray[np.float32]:
    """Sample a coherent pedal action instead of gas and brake together."""
    mode = random.random()
    if mode < 0.15:
        signed_throttle = 0.0
        brake = random.uniform(0.2, 0.8)
    elif mode < 0.25:
        signed_throttle = 0.0
        brake = 0.0
    else:
        direction = -1.0 if random.random() < 0.35 else 1.0
        signed_throttle = direction * random.uniform(0.15, 0.55)
        brake = 0.0
    steer = random.uniform(-0.7, 0.7)
    return np.asarray(
        (signed_throttle, brake, steer),
        dtype=np.float32,
    )


if __name__ == "__main__":
    main()
