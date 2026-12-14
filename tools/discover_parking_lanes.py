"""Discover straight right-side parallel-parking candidate lanes on a CARLA map."""

from __future__ import annotations

import argparse
import math

import carla


def _wrapped_degrees(angle: float) -> float:
    return (angle + 180.0) % 360.0 - 180.0


def _discover_segments(
    carla_map: carla.Map,
    *,
    min_length_m: float,
    step_m: float,
    bay_width_m: float,
    right_lane_types: tuple[carla.LaneType, ...],
) -> list[dict[str, float | int | str]]:
    """Trace straight road segments that have a usable right-side parking strip."""
    visited: set[tuple[int, int, int]] = set()
    candidates: list[dict[str, float | int | str]] = []

    def _has_right_bay(
        waypoint: carla.Waypoint,
        *,
        base_yaw: float,
        base_z: float,
    ) -> bool:
        right_wp = waypoint.get_right_lane()
        return (
            not waypoint.is_junction
            and right_wp is not None
            and right_wp.lane_type in right_lane_types
            and right_wp.lane_width >= bay_width_m
            and abs(waypoint.transform.location.z - base_z) <= 0.25
            and abs(_wrapped_degrees(waypoint.transform.rotation.yaw - base_yaw)) <= 2.0
        )

    for start_wp in carla_map.generate_waypoints(distance=step_m):
        if start_wp.is_junction:
            continue
        key = (start_wp.road_id, start_wp.lane_id, round(start_wp.s / step_m))
        if key in visited:
            continue
        base_yaw = start_wp.transform.rotation.yaw
        base_z = start_wp.transform.location.z
        if not _has_right_bay(start_wp, base_yaw=base_yaw, base_z=base_z):
            continue

        # Trace backwards only while the right-side bay remains valid, so bays
        # starting mid-road are never skipped.
        wp = start_wp
        while True:
            prevs = wp.previous(step_m)
            if len(prevs) != 1:
                break
            prev_wp = prevs[0]
            if (
                prev_wp.road_id != wp.road_id
                or prev_wp.lane_id != wp.lane_id
                or not _has_right_bay(prev_wp, base_yaw=base_yaw, base_z=base_z)
            ):
                break
            wp = prev_wp

        # Now walk forward collecting a straight chain with a right-side bay.
        chain: list[carla.Waypoint] = []
        base_yaw = wp.transform.rotation.yaw
        base_z = wp.transform.location.z
        while True:
            chain_key = (wp.road_id, wp.lane_id, round(wp.s / step_m))
            if chain_key in visited:
                break
            if not _has_right_bay(wp, base_yaw=base_yaw, base_z=base_z):
                break
            visited.add(chain_key)
            chain.append(wp)
            nexts = wp.next(step_m)
            if len(nexts) != 1:
                break
            next_wp = nexts[0]
            if next_wp.road_id != wp.road_id or next_wp.lane_id != wp.lane_id:
                break
            wp = next_wp

        if len(chain) * step_m < min_length_m:
            continue

        first_drive = chain[0]
        last_drive = chain[-1]
        first_bay = first_drive.get_right_lane()
        last_bay = last_drive.get_right_lane()
        if first_bay is None or last_bay is None:
            continue

        dx = last_bay.transform.location.x - first_bay.transform.location.x
        dy = last_bay.transform.location.y - first_bay.transform.location.y
        length = math.hypot(dx, dy)
        if length < min_length_m:
            continue

        yaw = math.degrees(math.atan2(dy, dx))
        lateral_offset = -math.hypot(
            first_drive.transform.location.x - first_bay.transform.location.x,
            first_drive.transform.location.y - first_bay.transform.location.y,
        )
        candidates.append(
            {
                "road_id": first_drive.road_id,
                "lane_id": first_drive.lane_id,
                "right_type": str(first_bay.lane_type),
                "origin_x": round(first_bay.transform.location.x, 2),
                "origin_y": round(first_bay.transform.location.y, 2),
                "origin_z": round(first_bay.transform.location.z, 2),
                "length_m": round(length, 1),
                "width_m": round(min(bay_width_m, first_bay.lane_width), 2),
                "yaw_degrees": round(yaw, 2),
                "approach_lateral_offset_m": round(lateral_offset, 2),
            }
        )

    candidates.sort(key=lambda item: float(item["length_m"]), reverse=True)
    return candidates


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=2000)
    parser.add_argument("--map", default="Town05_Opt")
    parser.add_argument("--min-length", type=float, default=45.0)
    parser.add_argument("--step", type=float, default=2.0)
    parser.add_argument("--bay-width", type=float, default=3.0)
    parser.add_argument(
        "--include-driving-right",
        action="store_true",
        help="Also accept a right-side Driving lane (multi-lane roads) as a parking strip",
    )
    parser.add_argument(
        "--dedupe",
        action="store_true",
        help="Keep only the outermost right candidate per road direction",
    )
    parser.add_argument("--limit", type=int, default=25)
    parser.add_argument(
        "--skip-load",
        action="store_true",
        help="Use the currently loaded world instead of calling load_world()",
    )
    args = parser.parse_args()

    client = carla.Client(args.host, args.port)
    client.set_timeout(120.0)
    world = client.get_world() if args.skip_load else client.load_world(args.map)
    lane_types = (
        (carla.LaneType.Parking, carla.LaneType.Shoulder, carla.LaneType.Driving)
        if args.include_driving_right
        else (carla.LaneType.Parking, carla.LaneType.Shoulder)
    )
    segments = _discover_segments(
        world.get_map(),
        min_length_m=args.min_length,
        step_m=args.step,
        bay_width_m=args.bay_width,
        right_lane_types=lane_types,
    )
    if args.dedupe:
        seen: set[tuple[int, int]] = set()
        deduped = []
        for pref in (("Parking", "Shoulder"), ("Driving",)):
            for seg in segments:
                key = (int(seg["road_id"]), 1 if int(seg["lane_id"]) > 0 else -1)
                if str(seg["right_type"]) in pref and key not in seen:
                    seen.add(key)
                    deduped.append(seg)
        deduped.sort(key=lambda item: float(item["length_m"]), reverse=True)
        segments = deduped
    print(f"Found {len(segments)} candidate straight lanes on {world.get_map().name}:")
    for idx, seg in enumerate(segments[: args.limit], start=1):
        print(
            f"{idx:2d}. road={seg['road_id']} lane={seg['lane_id']} "
            f"right={seg['right_type']} len={seg['length_m']}m "
            f"origin=({seg['origin_x']}, {seg['origin_y']}, {seg['origin_z']}) "
            f"yaw={seg['yaw_degrees']}deg width={seg['width_m']}m "
            f"approach_l={seg['approach_lateral_offset_m']}m"
        )


if __name__ == "__main__":
    main()
