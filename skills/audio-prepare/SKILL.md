---
name: audio-prepare
description: Inspect, normalize format, and align supplied song recordings or existing accompaniment before downstream processing.
---

# Prepare song audio
Use when the input is an existing recording, stems, or a proposed accompaniment. Do not acquire recordings; work with supplied files.

1. Inspect each file with ffprobe (codec, sample rate, channels, duration, start, sample format). Use the original lossless source if supplied. Preserve it unchanged and identify the recording/version.
2. Decode to a working PCM WAV or FLAC only if needed. Retain stereo, original sample rate unless a model mandates another, and adequate precision. Do not independently normalize stems, limit, resample repeatedly, or trim leading silence by default.
3. If accompaniment exists, validate it against the recording: compare landmarks, count-in, intro, breaks, ending, tempo, tonal/key changes, and edit differences. A global offset can be addressed only after checking several distant landmarks; changing offset indicates drift or a different arrangement. Don't force one song version onto another. Prefer a clean matching supplied backing; otherwise hand off to separation.
4. Keep the original timeline in integer milliseconds (or integer samples for mixing); document any offset or trim. Do not remove silence just to improve ASR.
5. Produce a small receipt: source file, recording label if known, measured audio properties, working path, offset convention (working time = source time + offset), and unresolved mismatches. Use `scripts/probe_audio.py FILE [FILE...]` for machine-readable metadata. Listen to representative intro/chorus/outro and any mismatches before declaring alignment.
