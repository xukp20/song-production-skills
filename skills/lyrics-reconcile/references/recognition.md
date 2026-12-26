# Recognition choices
Use local tooling when feasible. A clean vocal stem can help, but compare against the original to detect swallowed words.

- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) supports CPU int8 and compatible CUDA inference. Pick the model and language based on environment; start with a small/fast trial on difficult passages, compare a larger model if needed.
- [WhisperX](https://github.com/m-bain/whisperX) combines ASR, language-dependent forced alignment and optional speech diarization; singing and overlapping voices are outside ordinary speech assumptions. Check available alignment models and gated model requirements; do not upload audio or obtain credentials automatically.
- [Yohane](https://github.com/Japan7/yohane) is dedicated to lyrics-to-song alignment; its default tuned model is for Japanese romanized lyrics. Other languages require evaluation.

Avoid applying aggressive VAD to songs without auditing long notes, whispers, chorus, and re-entry after silence. If the model cannot resolve a word, preserve the corresponding interval and mark it for review rather than producing a confident guess.
