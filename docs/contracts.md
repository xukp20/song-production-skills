# Data boundaries

The repository is a skill collection, not a managed project service. Files can live anywhere. Prefer simple UTF-8 JSON sidecars, relative paths within a user-owned workspace, and immutable source files. No global manifest is required. All times are integer milliseconds on the source recording clock; use sample-index precision for signal editing. At each handoff record source/version, tool/model version when relevant, known offsets, evidence and uncertainty.

Suggested artifacts (only the display cue v1 format is enforced by the reference renderer):
- `audio.json`: supplied source and recording label, measured format/duration, working paths and timeline offset.
- `stems.json`: stem paths, labels, sample rate, channels, frame count, backend/model/parameters, residual problems.
- `segments.json`: unique IDs, source-language text, optional role IDs, candidate acoustic onset/end, confidence and evidence; translation object keyed by language; repeated words retain separate segment IDs.
- `roles.json`: semantic attribution intervals with one or more roles and evidence (an overlap is not a single singer); separate from assumed waveform tracks.
- `mixplan.json`: aligned tracks and explicit envelopes or DAW-equivalent edits; reference mixer accepts the small PCM plan in its own documentation.
- `cues.json`: finalized display blocks; one or two columns, language/text, optional role; may differ from acoustic timing. See schema and example.
- `visual-assets.json`: source provenance/rights, asset/reference IDs, model/prompt/version, dimensions, review decision and intended use. See visual-asset-generation for non-mandatory fields.
- `shot-plan.json`: optional contiguous half-open frame intervals, recording sample count/rate and rational fps; source-clock visual cuts independent of display cues. See narrative-mv for a validator and synthetic example.
- render profile: dimensions, fonts and sizes, margin and scene choices; reference renderer accepts static profile JSON.
- review receipt: per-layer pass/fail/uncertain, inspected intervals and concrete corrections.

A replacement backend should adapt to these boundaries rather than edit private configuration or require reprocessing unrelated layers. Use fresh artifact names so approved versions remain available. Stage checks reject invalid input; perceptual and semantic decisions remain reviewable. For unresolved singer attribution, preserve unknown/probable status in upstream evidence rather than convert it into invented certainty.
