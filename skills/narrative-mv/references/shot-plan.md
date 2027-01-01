# Optional frame-clock shot plan

A simple JSON contract for independent MV renderers. Use the exact recording sample count and sample rate, not rounded player duration; rational fps avoids floating-point drift. Frame intervals are zero-based and half-open. Round intended internal cut times once onto the same frame grid (nearest frame, deterministic ties); do not accumulate rounded per-shot duration. The final frame is included whenever needed to cover the final partial frame of audio: total = ceil(duration_samples × fps_num / (sample_rate × fps_den)). An export can end with at most one video frame of excess relative to audio. The original audio must not be cut to compensate. Use integer sample positions for edit anchors; subtitle cue milliseconds remain a separate representation of the same source clock.

```json
{
  "sample_rate": 48000,
  "duration_samples": 144001,
  "fps_num": 24,
  "fps_den": 1,
  "shots": [
    {"id": "opening", "start_frame": 0, "end_frame": 24, "asset_id": "room-wide", "kind": "still", "objective": "establish room"},
    {"id": "detail", "start_frame": 24, "end_frame": 48, "asset_id": "clock-detail", "kind": "still", "objective": "draw attention to time"},
    {"id": "return", "start_frame": 48, "end_frame": 73, "asset_id": "room-wide", "kind": "still", "objective": "return to opening", "reuse_reason": "intentional return to the same room"}
  ]
}
```

The small fixture is invented, contains no music or images, and lives under `assets/example-shot-plan.json`. Validate with:

```bash
python skills/narrative-mv/scripts/validate_plan.py skills/narrative-mv/assets/example-shot-plan.json
```

Required shot fields: id, start_frame, end_frame, asset_id, kind (still or motion), objective. For a repeated asset ID, include a nonblank reuse_reason on the subsequent shot. The validator rejects duplicate shot IDs, unordered/gapped/overlapping or zero-length shots, incomplete coverage, and unexplained asset reuse. Optional richer renderer fields may coexist. Transition metadata describes the visual layer only; dissolve overlaps can be implemented over the fixed cut boundary without changing output timing. The validator cannot verify that a transition is rendered properly or that different IDs represent genuinely different assets.

For motion shots include movement (cyclic, directional or none) and playback (once, loop, pingpong); only cyclic motion may be looped or reversed in a pingpong sequence. Deliberate narrative rewind is a distinct edit of already selected stills, not a motion-loop permission. Validate each actual used clip range independently, including the boundary.

A renderer may consume this plan as a template or adapt to an equivalent timebase. Keep per-asset version/provenance in a separate sidecar rather than embedding paths to private recordings here.
