# Backend selection
These are interchangeable tools, not required dependencies. Check installed versions and their model-specific capabilities before executing.

| Route | Typical environment | Use |
|---|---|---|
| UVR / Ultimate Vocal Remover (GUI or locally available CLI) | Windows and other supported platforms, CUDA where available | Model catalog incl. MDX/Roformer and Demucs; installed build dictates exact arguments. |
| [python-audio-separator](https://github.com/nomadkaraoke/python-audio-separator) | Linux/macOS/Windows; CPU, supported GPU acceleration including CUDA depending on installed runtime/model | Portable CLI/Python wrapper around several separation families. |
| [Demucs](https://github.com/facebookresearch/demucs) | CPU or PyTorch CUDA; version-dependent platform setup | Baseline for 2-/4-stem music separation; not a general singer separator. |
| [FFmpeg](https://ffmpeg.org/) | Most platforms | Format analysis/conversion, gain and mixing, not model-based singer separation. |

For a model-comparison trial, preserve identical sample rate, channels, source section and comparable listening level. Run model-default segment size and overlap first; increase overlap only when seams warrant the extra compute. A small GPU may require lower batch or segment size. Avoid enabling model ensembles, test-time augmentation or aggressive dereverb by default. They are optional, not guaranteed improvements.
GPU support and weight licenses vary. On CPU, prefer an affordable baseline and avoid unnecessary passes; if no suitable local model is available, use a provided stem or report the limitation. Do not present a fallback as tested merely because it is listed here.
