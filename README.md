<div align="center">

# Song Production Skills

**Composable Agent Skills for song audio processing, lyric alignment, multilingual stage subtitles, and narrative music videos.**

[![Checks](https://github.com/xukp20/song-production-skills/actions/workflows/check.yml/badge.svg)](https://github.com/xukp20/song-production-skills/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Skills](https://img.shields.io/badge/Agent_Skills-14-5865F2)

[简体中文](README.zh-CN.md) · [Skills](#skills) · [Install](#install) · [Quick start](#quick-start) · [Architecture](#architecture)

</div>

Create an instrumental or backing-vocal practice track, reconcile lyrics to a specific recording, render bilingual captions for a performance, or create a reference-led narrative still-image MV. **Start with the materials you already have and run only the stages you need.** Bring your own recordings, lyrics, scores, templates, and installed model backends.

## What makes it different?

- **Independent stages:** audio, lyric/role analysis, timing, design, rendering and review are separate Skills.
- **Song-aware decisions:** alternate soloists use one column; overlapping different lyrics can use stable two-column layouts. Keep long notes and backing-vocal tails intact.
- **Visual continuity:** distinguish stage backgrounds from narrative images, lock characters and locations, design speaker/listener blocking, eyelines and story-driven light, check intentional repeated motifs, and treat motion as optional.
- **Portable tools:** reference scripts use Python and FFmpeg; audio separation/ASR guidance covers interchangeable local backends instead of requiring one model, platform or account.
- **Reviewable results:** keep source audio untouched, distinguish evidence from guesses, reuse approved stems and cues when only a later layer changes.

## Install

Use an Agent Skills-compatible installer, or copy complete skill folders into the target harness's skill directory.

```bash
# Install all 14 Skills (choose the target agent when prompted)
npx skills add xukp20/song-production-skills

# Install only what you need
npx skills add xukp20/song-production-skills --skill lyrics-alignment
```

Offline/manual installation from a checkout requires just Python 3.10+:

```bash
git clone https://github.com/xukp20/song-production-skills.git
cd song-production-skills
python scripts/install.py --dest ~/.codex/skills --skill subtitle-render --dry-run
python scripts/install.py --dest ~/.codex/skills --skill subtitle-render
python scripts/doctor.py
```

For Claude Code, Cursor, Gemini CLI, or other compatible agents, specify their actual skill directory; Windows users can pass a quoted absolute path. Repeat `--skill` or use `--all`. The installer copies a whole leaf package, including its local scripts and assets; it refuses to overwrite and never changes agent configuration or downloads model weights.

## Skills

| Stage | Skill | Output / responsibility |
|---|---|---|
| Audio | [audio-prepare](skills/audio-prepare/) | Inspect format; confirm recording and backing match |
| | [vocal-separation](skills/vocal-separation/) | Select and compare instrumental/vocal/backing stems |
| | [vocal-role-analysis](skills/vocal-role-analysis/) | Identify solo/ensemble/overlap intervals with evidence |
| | [audio-mixing](skills/audio-mixing/) | Mix aligned stems; preserve intended vocals and tails |
| Lyrics | [lyrics-reconcile](skills/lyrics-reconcile/) | Match supplied score/text to recording; optional local ASR |
| | [lyrics-translation](skills/lyrics-translation/) | Meaning-preserving multilingual segments |
| | [lyrics-alignment](skills/lyrics-alignment/) | Acoustic onsets, endings and display times |
| Visual | [subtitle-layout](skills/subtitle-layout/) | Stable role columns, semantic line breaks, legibility |
| | [subtitle-visual-design](skills/subtitle-visual-design/) | Aspect ratio, safe areas, background/profile choices |
| | [visual-asset-generation](skills/visual-asset-generation/) | Reference-led characters, rooms and background art |
| | [narrative-mv](skills/narrative-mv/) | Frame-clock storyboard, staging, camera and lighting, still/motion review |
| | [subtitle-render](skills/subtitle-render/) | SRT, VTT, ASS, editable PPTX or MP4 |
| Review | [production-review](skills/production-review/) | Per-layer quality checks and scoped re-review |
| Workflow | [song-production](skills/song-production/) | Optional router; skip completed or irrelevant stages |

## Quick start

**Choose any entry point.** These are example requests for an agent, not a mandatory pipeline.

| Already have | Want | Skills to start with |
|---|---|---|
| Recording + matching backing | Multilingual stage video | lyrics-reconcile → alignment → layout → render |
| Recording only | Instrumental practice version | audio-prepare → vocal-separation → review |
| Reliable lead/backing stems | Backing retained, lead removed | audio-mixing → review |
| Supplied lyrics + actual recording | Timing and role corrections | lyrics-reconcile → vocal-role-analysis → lyrics-alignment |
| Approved display cues | New theme or aspect ratio | subtitle-visual-design → subtitle-render |
| Approved recording, cues and imagery | Narrative MV, static first | visual-asset-generation → narrative-mv → production-review |

### Validate an invented narrative shot plan

```bash
python skills/narrative-mv/scripts/validate_plan.py skills/narrative-mv/assets/example-shot-plan.json
```

The checker verifies frame coverage and explicitly marked image reuse, plus optional motion playback constraints. It does not render scenes or judge image/voice quality. Advanced scene composition/animation uses a separate suitable editor; the reference subtitle renderer remains a static baseline.

### Render the included invented test fixture

No recording is needed for this example; it is text and silent visuals only.

```bash
python skills/subtitle-render/scripts/render.py examples/cues.json out/sample.srt
python skills/subtitle-render/scripts/render.py examples/cues.json out/sample.ass
python skills/subtitle-render/scripts/render.py examples/cues.json out/sample.mp4
```

Optional editable slides and widescreen profile:

```bash
python -m pip install python-pptx
python skills/subtitle-render/scripts/render.py examples/cues.json out/sample.pptx --profile skills/subtitle-render/assets/classic-16x9.json
```

<table>
<tr><td align="center"><strong>4:3 · Stage</strong></td><td align="center"><strong>16:9 · Widescreen</strong></td></tr>
<tr>
<td><img src="docs/images/duet-4x3.png" alt="4:3 bilingual two-column render" width="400"></td>
<td><img src="docs/images/duet-16x9.png" alt="16:9 bilingual two-column render" width="400"></td>
</tr>
</table>

Actual reference-renderer output from the original test text, not a screenshot of a real song. Static black is the baseline; provide your own background/profile or use another renderer. SRT/VTT flatten columns; PPTX is editable but not auto-advancing. ASS/MP4 have static positioned captions, not per-syllable highlighting.

## Architecture

```mermaid
flowchart LR
    A[Supplied recording] --> P[Audio prepare]
    P --> S[Optional separation]
    S --> M[Optional mix]
    P --> R[Role evidence]
    T[Supplied text or score] --> L[Reconcile lyrics]
    P --> L
    L --> X[Optional translation]
    X --> Y[Align to recording]
    R --> Y
    Y --> C[Display cues]
    C --> V[Render]
    D[Visual profile / assets] --> V
    D --> N[Optional narrative shot plan]
    P --> N
    C --> N
    N --> NV[Narrative MV render]
    C --> NV
    M --> NV
    NV --> Q
    M --> V
    V --> Q[Review]
    M --> Q
```

The arrows describe possible handoffs, not required dependencies. Audio and caption branches can run separately. The renderer only needs prepared cues plus optional audio and art. See the [v1 cue schema](schemas/cues.schema.json), [example](examples/cues.json), and [data boundaries](docs/contracts.md).

## Local tooling and validation

| Need | Reference route |
|---|---|
| Probe, convert, mix, render | [FFmpeg](https://ffmpeg.org/), bundled small Python helpers |
| Music source separation | UVR, [audio-separator](https://github.com/nomadkaraoke/python-audio-separator), [Demucs](https://github.com/facebookresearch/demucs) as installed ([backend guide](skills/vocal-separation/references/backends.md)) |
| Transcribe / align | [faster-whisper](https://github.com/SYSTRAN/faster-whisper), [WhisperX](https://github.com/m-bain/whisperX), suitable singing aligner ([recognition guide](skills/lyrics-reconcile/references/recognition.md)) |
| Editable presentation | `python-pptx` (optional) |

Use `python scripts/doctor.py` to discover local tools. CPU, CUDA, macOS acceleration and weight licensing vary by backend/model. These are candidate routes, not a permanent ranking. A typical audio-only environment does not need PPTX or video packages.

```bash
python -m unittest discover -s tests -v
```

CI runs the core tests on Linux, macOS and Windows. Linux explicitly verifies FFmpeg features and runs the video integration test; other platforms run it when FFmpeg is installed. Test cases include isolated skill installation, non-ASCII/space-containing paths, invalid cue timing, dual-column layout, editable slides, clipping, and exact shot-partition / motion-mode invariants. Successful tests do not establish model quality, vocalist identity or musical correctness.

## Scope & license

This is a workflow/skill collection, not a music sourcing service, universal separation model, or automatic publication system. Work with user-supplied or otherwise authorized materials; no recordings, existing song lyrics, protected scores, credentials, or model weights are shipped. External tools and models have their own licenses. The code and original documentation are [MIT licensed](LICENSE).
