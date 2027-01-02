---
name: song-production
description: Orchestrate independent song audio, lyric verification, timing, subtitle, narrative visual and render steps according to provided assets and requested deliverables.
---

# Song production orchestration
Start with existing user-authorized material. Do not acquire protected recordings, sheet music or missing songs. Identify deliverable(s), language, ratio, requested audio variant, supplied recording/version, existing accompaniment and lyrics; ask only about materially missing decisions.

Select minimum necessary modules; if an installed skill is absent, follow equivalent locally appropriate steps or report the limitation. No skill must invoke another agent or install a dependency automatically.

| Need | Module if installed |
|---|---|
| Inspect supplied audio, align existing backing | audio-prepare |
| Create instrumental or separation candidates | vocal-separation |
| Attribute contrasting singers/ensemble | vocal-role-analysis |
| Selective backing retention or role practice | audio-mixing |
| Verify supplied lyrics / compare versions / transcribe supplied recording | lyrics-reconcile |
| Translate verified segments | lyrics-translation |
| Align text to actual singing | lyrics-alignment |
| Stable bilingual/multilingual display blocks | subtitle-layout |
| Theme, ratio, background | subtitle-visual-design |
| Reference-led artwork and identity continuity | visual-asset-generation |
| Narrative still/motion MV | narrative-mv |
| Render subtitle/PPTX/video | subtitle-render |
| Acceptance | production-review |

Treat audio and lyric/subtitle branches independently. Input can be just audio, just lyrics, just timed subtitle data, or any combination. If supplied backing is correct, skip separation; if supplied cue timing and translation are accepted, skip the entire lyric process; if only audio is requested, do not render. When roles are uncertain, gather evidence and mark only disputed segments. For a new background reuse approved cue/audio data. When timing changes, rerender affected video or slide artifacts only.

For narrative work, keep shot intervals on one integer frame clock independent of caption cue transitions. A still-image MV and stage-subtitle video can reuse aligned approved audio and cues but have distinct visual plans. Only use motion if appropriate; review raw clips and retain the approved still fallback. Publication, if requested, is a separate user-approved operation.

Use integer ms source-clock segments; editable text with stable IDs/languages; separated tracks with sample-rate/offset metadata; explicit gain plan; display cue JSON; render profile; per-layer receipts. Store outputs in a user-chosen workspace; do not mandate a particular directory, account or provider. Never modify source files. Show a small sample when unresolved aesthetic decisions warrant it. Provide requested outputs with known limitations, preserve human approval boundaries.

Before releasing any requested variant, complete the [short pre-release checklist](../production-review/SKILL.md#short-pre-release-checklist) against the actual exports. Use the original specialty skill for each detailed criterion; log evidence and resolve failures rather than treating the checklist as automatic approval. Human acceptance of a retained-backing mix allows that tested procedure to inform future candidates, not universal validation of its model or thresholds.
