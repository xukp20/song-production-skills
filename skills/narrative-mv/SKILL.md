---
name: narrative-mv
description: Design and assemble song-driven narrative still-image or optional image-to-video sequences with exact shot timing, scene continuity, independent subtitles, and artifact-level quality checks.
---

# Narrative music-video workflow

Use supplied or otherwise authorized music/lyrics and visual material only. This workflow differs from a performance-subtitle video: pictures carry the story; bilingual captions occupy a compact fixed safe zone, normally at the bottom. Stage background and MV can share the approved recording, lyric/role evidence and timing, but retain distinct shot and render profiles.

1. Freeze the recording identity and sample-based duration. Reconcile lyric timing and roles before locking visual cues. Work with the actual recording rather than timestamps from another mix or score.
2. Summarize the song's plot/emotional chapters and create shot-sized narrative beats in recording order. Give each shot a literal or symbolic objective, time window, reference IDs, composition, continuity and visual treatment. Aim for a fresh view per meaningful beat (often one or two lyric units); allow longer shots deliberately if the content warrants it. Do not fill timing with unrelated images or force identical shot lengths. For retellings or flashbacks, establish shared geography, characters and visual anchors; repeat only deliberately.
3. Use visual-asset-generation or an equivalent workflow for original stills. Preserve clear framing, image quality and fixed identities. Prefer stills as the reliable baseline. Set a single frame clock and partition the whole recording into contiguous half-open shot intervals; no gaps or overlaps. See [shot plan](references/shot-plan.md) and the bundled validator for a portable static/motion plan format. Subtitle timing is independent; keep a held note visible when images change.
4. Optional motion only when requested or it materially improves the shot. Read [motion and transitions](references/motion-and-transitions.md) before using generated clips. Review stills first; a failed clip falls back to its approved still. Use original frames, restrained transitions and one consistent grade; avoid automatic pans or zooms as filler.
5. Assemble a silent visual test if helpful, then combine with supplied approved audio and verified captions. Use FFmpeg or an appropriate editor; subtitle-render provides a simple static baseline and does not automatically implement a shot timeline. Do not alter supplied audio speed or recreate missing protected music to fit visuals. Use the same visual timeline for alternate audio versions only when the mixes are aligned.
6. Inspect cut frames and end frames, caption visibility and line breaks, story/cue correspondence, continuity and media decode. Keep source assets, timing plan, edit decisions and render settings; produce output versions separately. Use production-review for delivery acceptance and [release preparation](references/release-preparation.md) when requested. Do not publish automatically.

The plan checker is deterministic but does not judge images, music or the story. A visually approved full draft remains the acceptance boundary.
