---
name: audio-mixing
description: Assemble supplied or separated audio stems into clean accompaniment, backing-vocal or selective rehearsal variants with interval-aware gains.
---

# Audio mixing
Select the requested variant: unmodified original, pure instrumental, backing-retained (remove lead), or a role-specific rehearsal mix when reliable isolated parts exist. Do not simulate missing copyrighted parts or assume a chorus is expendable.

- Confirm sample rate/channel/length and source-clock alignment of stems. Keep an immutable copy and avoid independently normalizing or repeatedly transcoding them. Check that stereo and gain relationships are preserved.
- Pure instrumental: prefer a verified matching backing or the best validated instrumental stem. Backing-retained: start with instrumental and a separately estimated backing stem. Remove only the intended foreground; don't gate all vocals wherever a lead enters. Where lead/backing separation is weak, compare alternative models or use a conservative interval; record leakage and compromises.
- For back-and-forth passages, set gains using explicit intervals based on actual vocal onsets and endings, not subtitle display times. Preserve backing consonants, decays and reverb; avoid muting a tail just because a lead starts. Use short context-appropriate fades around transitions, and never crossfade unrelated song sections. Overlapping sounds may not be perfectly separable.
- Sum aligned tracks in floating point with headroom. Avoid clipping, unexpected channels, loudness jumps and destructive limiting; optional loudness changes should match the intended output. Loudness measurements alone do not select the best mix.
- Where audio excerpts are assembled for a separately requested source exhibit or edited soundtrack, select complete phrases from the authorized material rather than ending mid-note to fit a slide. Inspect the previous phrase ending and next entrance together; prefer native rests to synthetic silence or crossfading unrelated music. Record excerpt source/in/out and output sample positions.
- Review isolated boundary clips and full-song listen, detect obvious lead bleed, missing backing, abrupt cuts, phase artifacts, drift and clipping. Compare original and pure instrumental. Keep the previously approved variants unchanged unless the requested edit affects them.
- `scripts/mix_pcm.py PLAN.json output.wav` mixes aligned equal-rate PCM WAVs with explicit per-track gain envelopes, rejecting clipping by default. It does not separate voices, auto-align or infer fades. See its --help or [plan example](references/mix-plan.md).
