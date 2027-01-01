#!/usr/bin/env python3
"""Validate an MV shot partition on a rational frame clock (no media required)."""
import argparse
import json
from pathlib import Path

def integer(value, field, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{field} must be an integer >= {minimum}")
    return value

def nonblank(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be nonblank text")
    return value

def total_frames(sample_count, sample_rate, fps_num, fps_den):
    n = integer(sample_count, "duration_samples", 1) * integer(fps_num, "fps_num", 1)
    d = integer(sample_rate, "sample_rate", 1) * integer(fps_den, "fps_den", 1)
    return (n + d - 1) // d

def nearest_frame(sample_index, sample_rate, fps_num, fps_den):
    n = integer(sample_index, "sample_index") * integer(fps_num, "fps_num", 1)
    d = integer(sample_rate, "sample_rate", 1) * integer(fps_den, "fps_den", 1)
    return (2 * n + d) // (2 * d)

def validate(plan):
    if not isinstance(plan, dict):
        raise ValueError("plan must be an object")
    expected = total_frames(*(plan.get(k) for k in
                             ("duration_samples", "sample_rate", "fps_num", "fps_den")))
    shots = plan.get("shots")
    if not isinstance(shots, list) or not shots:
        raise ValueError("shots must be a nonempty array")
    ids, assets, cursor = set(), set(), 0
    for i, shot in enumerate(shots):
        if not isinstance(shot, dict):
            raise ValueError(f"shot {i}: expected object")
        prefix = f"shot {i}: "
        sid = nonblank(shot.get("id"), prefix + "id")
        if sid in ids:
            raise ValueError(prefix + "duplicate shot ID")
        ids.add(sid)
        asset = nonblank(shot.get("asset_id"), prefix + "asset_id")
        if asset in assets:
            nonblank(shot.get("reuse_reason"), prefix + "reused asset requires reuse_reason")
        assets.add(asset)
        nonblank(shot.get("objective"), prefix + "objective")
        a = integer(shot.get("start_frame"), prefix + "start_frame")
        b = integer(shot.get("end_frame"), prefix + "end_frame")
        if a != cursor or not a < b <= expected:
            raise ValueError(prefix + "gap, overlap, nonpositive interval, or beyond total duration")
        cursor = b
        kind = shot.get("kind")
        if kind not in ("still", "motion"):
            raise ValueError(prefix + "kind must be still or motion")
        if kind == "motion":
            movement, playback = shot.get("movement"), shot.get("playback")
            if movement not in ("cyclic", "directional", "none") or playback not in ("once", "loop", "pingpong"):
                raise ValueError(prefix + "motion requires valid movement and playback")
            if movement != "cyclic" and playback != "once":
                raise ValueError(prefix + "noncyclic motion must play once")
    if cursor != expected:
        raise ValueError("shot partition does not cover complete recording")
    return {"frames": expected, "shots": len(shots), "unique_assets": len(assets)}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan", type=Path)
    args = p.parse_args()
    try:
        result = validate(json.loads(args.plan.read_text(encoding="utf-8")))
        print(json.dumps(result))
    except (OSError, ValueError) as exc:
        p.exit(1, f"Invalid plan: {exc}\n")

if __name__ == "__main__":
    main()
