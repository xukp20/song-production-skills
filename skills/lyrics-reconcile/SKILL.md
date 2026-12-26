---
name: lyrics-reconcile
description: Reconcile supplied lyric texts, scores, and recording versions; use ASR of supplied audio as auxiliary evidence and record unresolved differences.
---

# Lyrics reconciliation
Use only supplied lyrics, scores or authorized recordings. The task begins with material already available; no source acquisition. Transcribe the supplied recording when text is absent; never complete missing material from memory.

1. Label every edition and recording. Read supplied PDFs with a local parser; use page images or OCR when needed. Note repeat signs, alternate verses, dialogue, role cues and arrangement changes. A score can reflect a different cast/edition.
2. Prefer authoritative version-matching text over ASR. Make a local ASR pass over original or isolated vocals for candidate discrepancies. Whisper/faster-whisper may confuse musical vowels, repeated words, backing phrases, multilingual text and extended notes. ASR is evidence, not ground truth. Consult [recognition choices](references/recognition.md).
3. Align candidate phrases (including repeats) to the actual recording. Normalize apostrophes and punctuation for comparison but retain meaning and orthography in display. Track omissions, substitutions, insertions and speaker assignments separately. Do not conflate different versions into one text.
4. Listen around each ambiguous word, compare supplied source evidence and review conflicts. Mark confirmed/probable/unknown with source reference and time range; don't silently resolve uncertain words using plausibility alone.
5. Return canonical ordered lyric segments with stable IDs, original text, language, optional role and evidence; separate editorial corrections from translations. Preserve an audit of the changed lines only. A later correction should invalidate affected alignment/translation, not unrelated audio processing.
