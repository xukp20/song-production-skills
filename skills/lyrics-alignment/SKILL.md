---
name: lyrics-alignment
description: Align reconciled supplied lyrics to supplied song audio and make reviewable onset/end timestamps, including long notes, silence and overlapping singing.
---

# Align lyrics to audio
Align the exact recording first, not a related edition. Keep acoustic limits separate from display timing.

1. Version-check segment order and repeats; create stable IDs. Use supplied timestamps as anchors only after verifying against the actual audio.
2. Obtain candidate word or syllable times from ASR/forced alignment (e.g. faster-whisper, WhisperX, or a suitable singing alignment model). Use locally available tools. On layered passages align each reliably separable voice independently or manually; don't pretend a mixed speech aligner can separate singers.
3. Refine against original playback or spectrogram and phonetic landmarks; confirm first consonant/vowel, held ending, next onset, actual gaps, repeated words. Pay special attention to crossings, very quiet pickup notes, and the coda. Record measured onset/end_ms and confidence separately from subtitle display times.
4. Default stage-subtitle cue enters about 100–300 ms before the actual onset if that does not cut a prior line, holds through the audible ending, then transitions near the next onset. In a rapid exchange prefer a smaller lead (even zero) to cutting a previous note. Remove text during a long genuine break if desired. Continuous overlapping lines need parallel lanes, not truncation. No universal timing offset. A new visual shot is not an acoustic boundary; do not reveal a new line or remove the previous one merely because the picture cuts.
5. Return source-clock integer-millisecond segments and proposed non-overlapping display blocks. If acoustic sounds overlap but display cues cannot, group the same lyric or use intentional simultaneous columns in subtitle layout. Do not shift an entire timeline to fix one passage.
6. Review with playback of the exact source, then check the accompaniment is aligned. Compare cues near intro, verse changes, quickest lines, longest holds and outro. Flag any timing that remains uncertain.
