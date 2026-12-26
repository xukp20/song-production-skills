---
name: vocal-separation
description: Separate supplied music into instrumental, vocals, or lead/backing candidates; select a local backend and compare separation quality.
---

# Vocal separation
Start from authorized local/connected audio, not an external source. A supplied matched backing may already meet the goal. Separation is a model estimate, not a reconstruction of missing parts.

- Two-stem (vocals/instrumental) is the default for ordinary instrumental or vocal reference. Use a music-specific three-stem/multi-stage model for lead vs backing only if the deliverable requires retaining backing voices. Four-stem instrument models are not automatically lead-vs-choir separators.
- Choose a backend based on installed models, device and licensing; consult [backends](references/backends.md). Don't install large weights or use remote inference implicitly. Provide model identifier and exact parameters; record untested alternatives separately from tested routes.
- Use a lossless float/24-bit intermediate, preserve length/channels/sample rate, and confirm stems align sample-accurately before recombining. Prefer the original for times where no edit is needed. Run short difficult sections first where the backend supports adequate context; avoid seam artifacts.
- Compare candidates level-matched across quiet vocals, loud consonants, dense chorus, reverb tails and instrumental breaks. Check vocal leakage vs musical fullness, phasing, artifacts, clipping, and timing. Spectral metrics or residual sums are only diagnostics; listen. Prefer a less destructive model if gains are negligible.
- Output named stems and a receipt: source/version, backend/model/weights version, device, sample rate, channel count, paths and latency/offset. Do not claim isolated lead/backing if overlapping voices cannot reliably be separated. Mark residual issues; do not invent missing material.
