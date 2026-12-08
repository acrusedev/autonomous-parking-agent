"""Run Gymnasium and SB3 interface checks against a live ParkingEnv."""

import argparse

from stable_baselines3.common.env_checker import check_env

from autonomous_parking_agent.parking_env import ParkingEnv


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000)
    args = parser.parse_args()

    env = ParkingEnv(host=args.host, port=args.port)
    try:
        check_env(env, warn=True, skip_render_check=True)
    finally:
        env.close()
    print("ParkingEnv passed the SB3 environment checker.", flush=True)


if __name__ == "__main__":
    main()
