---
name: subtitle-render
description: Render prepared timed lyric display blocks into SRT, VTT, ASS, editable PPTX slides, or MP4 using portable profiles and supplied assets.
---

# Render subtitles
Use a validated normalized display cue JSON. This skill is independent of audio separation, transcription and image generation; it does not decide content or infer timing.

- Choose output format: SRT/WebVTT for interchange (two columns flattened), ASS for positioned lyrics, PPTX for editable cue slides, MP4 for timed playback. Use an existing user template or create a suitable 4:3/16:9 profile. The reference exporter creates simple editable single/two-column slides with original text, not an elaborate presentation.
- Use the included `scripts/render.py` with a profile in `assets/`: see [render options](references/rendering.md). Input cue timing is integer milliseconds. Keep semantic line breaks and columns fixed; merge only as approved. No automatic overwriting of inputs or previous outputs.
- A background image can be supplied; use correct ratio and avoid text collision. Advanced scenes/transitions, per-word effects, RTL/mixed-script shaping or complex PPTX styling may require a dedicated approved renderer (e.g. custom HTML/Remotion or slide tooling). Do not claim the reference renderer supports them automatically.
- Verify output metadata via ffprobe, sample rendered frames near start/end and at the longest multilingual/dual-column block, check glyph coverage and bounds. Playback alignment with recording and accompaniment is a separate acceptance step. Reuse exactly the same cue document for variants with identical timelines; do not silently stretch or shorten audio to fit.
