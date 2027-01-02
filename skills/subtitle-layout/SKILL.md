---
name: subtitle-layout
description: Plan readable single- or multi-language lyric subtitles, including line breaks, named roles, ordinary alternation and simultaneous different lines.
---

# Subtitle layout
Inputs: reconciled, timed segments and desired display ratio/languages. Output normalized display blocks with stable IDs. Layout is separate from timing and text.

- Use one full-width column for solo, ensemble singing the same words, and normal alternating singers. Use two columns only for meaningful simultaneous distinct text. Maintain columns across a continuous overlapping passage even through a brief gap; don't switch between layouts mid-phrase or duplicate identical lyrics.
- Use actual character/role names only where confirmed; distinguish performers from roles. Optional role labels are small but readable and have adequate top padding. Unknown roles should remain visibly uncertain in review, not be guessed for final output.
- Wrap each language at natural semantic units (respect compounds, names, modifiers, prepositions, negation, punctuation and script-specific rules). Keep bilingual lines aligned semantically, not necessarily one-to-one by physical line. Split a long phrase into consecutive cues only when vocal boundaries make it natural; don't move an entire remainder into a future phrase just to fit.
- Prefer consistent font family/weight and relative hierarchy across cues. Test longest source and translation text at actual dimensions with the intended installed fonts, not character counts alone. 4:3 and 16:9 are separate layouts; smaller labels/margins aren't an excuse for unreadable subtitles. Ensure glyph coverage for multilingual scripts.
- Structure each non-overlapping display block as start_ms/end_ms, stable id, columns (1 or 2, invariant order through true duet), each with optional role and ordered lines of language/text. A line text may contain intentional newline. A column with empty lines can be used for a brief break within a sustained duet. Full format and validation are in [cue format](references/cues.md).
- Inspect rendered longest/simultaneous/rapid transitions, verify no clipping, collision, premature reveal or flicker, and preserve meaningful blank intervals.

Before release, review each actual wrapped line for complete phrases; geometry alone cannot detect a split fixed expression, name, or Chinese word. Store manual display breaks separately from source lyrics and acoustic events. Inspect adjacent cues and flag very short empty frames inside a continuing passage (e.g. 1–3 frames); if truly a display-only gap, hold the outgoing readable cue until the next begins, without changing audio events or revealing incoming lyrics early. Preserve meaningful musical rests and deliberate blanks.
