---
name: production-review
description: Review song-production artifacts for lyric/version, timing, roles, audio quality, subtitle layout, and export correctness; target changed layers.
---

# Production review
Review the requested deliverable against its supplied source and stated variant. Distinguish findings from untested claims; do not declare a song approved solely from an automated check.

- Inputs/version: correct recording, supplied score/text, repeat/order, role labels, source-clock alignment. Evidence and uncertainty documented.
- Subtitle: correct semantic units and translations; actual onset/end vs display; held notes; silence; ordinary alternation single-column; simultaneous distinct lyrics stable columns. Check longest text in all languages, labels, glyphs, frame/slide ratio and safe margins.
- Audio: compare original and requested backing, monitor residual lead and retained backing tails, transitions, musical fullness, clipping, channels, and drift. Listen at matched levels. Check original vs accompaniment separately; similar video layouts don't imply same audio.
- Narrative: verify shot partition, each visual asset and recurring character/space continuity; verify intentional repeated anchors, exact cue boundaries independent of cuts, every used motion clip for temporal deformation or backward movement including background people. Check chosen frame and subtitle overlay, not only raw generated media. Check featured role against actual recording/cue evidence, who is addressing whom, deliberate choice of subject, each gaze target and torso/head orientation, reciprocal gaze or deliberate avoidance, shot/reverse-shot eyeline match, meaningful rather than accidental occlusion, camera-axis continuity, spatial anchors/lighting states and natural anatomy. Compare to the approved still baseline. For every intended visual/subtitle boundary check actual decoded frames on both sides where practical, not just theoretical timing.
- Deliverable: probe codec/rate/duration/frame dimensions; inspect representative frames. Check final file opens and is not unexpectedly truncated. For alternate backgrounds using identical audio/cues, reuse validated layer evidence and inspect differences. For editable source, check that text remains editable and cue order complete.
- If a source exhibit is included, check source links, attribution, actual rights status, transcribed text and translation against legible originals. Verify native chapter markers and public submission only when separately authorized; a timestamp list or an upload is not proof of those controls.
- A separate reviewer can inspect numbered contact sheets with source/cue context and return per-ID evidence, severity and a minimal correction. Verify the actual output and reject advice that conflicts with recording/scene facts. Record whether review covered stills, decoded frames, motion or actual listening; do not substitute one for another.
- Record per-layer pass/fail/uncertain, time ranges, evidence and proposed fix. Automated checks cannot determine singer identity, lyrical meaning or perceptual mix quality. Rerun only changed layers plus affected outputs. Retain approved versions and avoid publishing or uploading without explicit authorization.

## Short pre-release checklist
Use this as a final gate, not a second copy of the production rules. Open the referenced skills for the full criteria. Fill PASS / FAIL / N/A and concrete evidence for each applicable row; unresolved failures block release. A human-approved visual/audio layer can be reused, but verify actual changed exports.

- [ ] Recording/version, lyric order, repeat, translation, named roles and uncertain cases — [lyrics-reconcile](../lyrics-reconcile/SKILL.md), [lyrics-translation](../lyrics-translation/SKILL.md), [vocal-role-analysis](../vocal-role-analysis/SKILL.md).
- [ ] Independent acoustic and display clocks; first/last words, hold/response/overlap, no early disappearances or one-frame blank flicker — [lyrics-alignment](../lyrics-alignment/SKILL.md), [subtitle-layout](../subtitle-layout/SKILL.md).
- [ ] Final installed fonts/profile, hierarchy, semantic line breaks (no orphan words/punctuation or split compounds), stable language spacing/role anchors and genuine overlap columns; inspect every wrapped line and densest actual frames, not just width flags — [subtitle-layout](../subtitle-layout/SKILL.md), [subtitle-render](../subtitle-render/SKILL.md).
- [ ] Background legibility with real glyphs; narrative continuity, eye lines, anatomy, lighting, motion and transitions; compare actual rendered frames to approved artwork — [subtitle-visual-design](../subtitle-visual-design/SKILL.md), [narrative-mv](../narrative-mv/SKILL.md).
- [ ] Correct audio selection; instrumental/retained backing audition separately, lead removal and overlapping backing tails both pass; clip/phase/drift checked — [audio-mixing](../audio-mixing/SKILL.md).
- [ ] All intended export variants decode; dimensions, frame/sample counts, start/end, codec, sync and actual boundary frames match. Verify reused audio/visual tracks and consistent timing.
- [ ] Cover, title, description, order, source/rights, references and chapters as applicable; private editable project and accepted masters recoverable — [release preparation](../narrative-mv/references/release-preparation.md).
- [ ] Human approval of actual content/version and separate authorization to publish; verify platform state after submission. Do not mark publication complete because files exist.
