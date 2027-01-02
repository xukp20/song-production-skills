---
name: vocal-role-analysis
description: Analyze singer roles, lead/ensemble passages, alternation, and overlapping voice lines using supplied audio, score or video evidence.
---

# Vocal role analysis
Separate semantic attribution (who sings which words) from waveform separation (which stem contains a sound). Do not infer verified identity from a single embedding.

1. Inventory known roles from supplied score, version metadata or cast sheet. A stage/film character label is not necessarily the performer identity on another recording. Keep these fields distinct; don't assign a real identity without evidence.
2. Mark clear solo reference anchors for each role from the same recording, then compare uncertain intervals using vocal stem listening and, if available, singer embeddings/clustering. Use repeated anchors with different pitch/range. Speech diarization can suggest boundaries, not prove singing identity.
3. For simultaneous lines, distinguish same lyric in harmony, overlapping different lyrics, call-and-response with brief overlap, and true ensemble. Do not split ordinary alternation into simultaneous lines. Use supplied footage only if lip movement matches that recording; editing and playback can mislead.
4. Prefer score evidence that matches the actual production; a rearranged choir part is not proof of recording roles. Compare audible consonants, timbre, entrances and tails. Treat conflicting evidence as uncertainty; use role IDs or Unknown rather than confident guesses.
5. Return intervals and an evidence table. An interval may have multiple active roles; each vocal line has a separate role ID, start_ms, end_ms, text/segment reference, relation (lead/backing/ensemble/overlap/unknown), and status (confirmed/probable/unknown). If using a singer-separation model, preserve unmodified stem tracks for review.
6. Check boundaries where solo becomes chorus, chorus answers solo, and the final coda. Ask for a review of uncertain hard cases only. Role evidence should guide a mix plan, not guarantee clean waveform extraction.

Optional tools: music-specific singer embeddings if locally available, spectrograms, waveform views, supplied score/film; speech tools such as pyannote/WhisperX are supplementary and are not reliable for layered singing. Do not identify performers by face or claim biological identity from audio.

## Independent acoustic events
Keep role events on the source sample clock (or explicit ms with sample-rate mapping), separate from caption blocks. For each foreground and support event record role, stem candidate, actual onset, sustained body, tail/release, evidence and confidence; allow intervals to overlap, including a preceding response still sounding beneath the next lead. A display cue may merge, split, or hold words for readability; its end is not a mix gain cutoff. Distinguish coincident lead/backing, confirmed backing-only cores and uncertain leakage. Save untouched stems and evidence so subsequent mixing can independently adjust only changed events.
