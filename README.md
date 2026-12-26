# Song Production Skills

[简体中文](README.zh-CN.md)
Portable, composable Agent Skills for working with **supplied** song recordings, lyric documents and accompaniment, from audio preparation to multilingual stage subtitles and review. Use one skill independently, or combine the stages for a complete deliverable. No mandatory model provider, DAW, OS, account, project layout or media acquisition step.

## Skills

| Skill | Goal |
|---|---|
| [audio-prepare](skills/audio-prepare/) | Probe, version-check and align supplied recordings/backing |
| [vocal-separation](skills/vocal-separation/) | Choose and evaluate instrumental/vocal/backing separation |
| [vocal-role-analysis](skills/vocal-role-analysis/) | Attribute intervals to roles, lead and ensemble with evidence |
| [audio-mixing](skills/audio-mixing/) | Mix aligned tracks, preserve backing and natural tails |
| [lyrics-reconcile](skills/lyrics-reconcile/) | Reconcile supplied text/score/recording, optional local ASR |
| [lyrics-translation](skills/lyrics-translation/) | Meaning-preserving linked multilingual segments |
| [lyrics-alignment](skills/lyrics-alignment/) | Acoustic onsets/endings and display timing |
| [subtitle-layout](skills/subtitle-layout/) | Semantic wrapping and stable simultaneous/alternating roles |
| [subtitle-visual-design](skills/subtitle-visual-design/) | Aspect ratios, profiles and optional visual backgrounds |
| [subtitle-render](skills/subtitle-render/) | Export prepared cues (SRT/VTT/ASS/editable PPTX/MP4) |
| [production-review](skills/production-review/) | Evidence-based quality gates and scoped re-review |
| [song-production](skills/song-production/) | Optional workflow router; skip completed steps |

Each skill directory is self-contained as an instruction package. Scripts and references are copied with the skill. The orchestration skill is optional; it routes to available modules rather than requiring them all.

## Install

For an Agent Skills-compatible harness, use its skill installer or copy the desired entire skill directory into its skills directory. For example, using the community skills CLI:
```sh
npx skills add xukp20/song-production-skills --skill subtitle-layout
```
Or check out this repository and use the included offline installer:
```sh
python scripts/install.py --dest ~/.codex/skills --skill subtitle-layout --dry-run
python scripts/install.py --dest ~/.codex/skills --skill subtitle-layout
```
For Windows use the actual user skill path. For another harness specify the corresponding skills directory; this installer does not edit its configuration. Use multiple `--skill` options or `--all`. Existing names are refused by default. The CLI above is an example; harnesses differ.

## Workflow

```text
supplied recording ── audio prepare ── optional separation ── optional mix ── audio
        │
        └── supplied text/score ── reconcile ── translate ── align ── layout ── cues
                                               role analysis ───┘
                                  visual profile ── render (cues + optional audio)
                                                               │
                                                           review
```

Each stage can be skipped or replaced. If you already have a correct backing, don't separate again. If you have accepted timings, render directly. Change artwork without rerunning ASR or audio separation. The small [cue contract](schemas/cues.schema.json) defines the portable renderer input; see [example](examples/cues.json) and [design notes](docs/contracts.md). All sample text is newly written for testing; no songs, lyrics from existing works, scores, recordings, or model weights are distributed.

## Reference scripts

- Probe: `python skills/audio-prepare/scripts/probe_audio.py local.wav`
- Mix: `python skills/audio-mixing/scripts/mix_pcm.py plan.json out.wav` (equal-length aligned PCM16/24 input; no separation; [plan](skills/audio-mixing/references/mix-plan.md)).
- Export: `python skills/subtitle-render/scripts/render.py examples/cues.json example.ass`.
- Editable slides: same renderer with `example.pptx`; requires python-pptx.
- Video: same renderer with `example.mp4 --audio provided.wav`; requires FFmpeg/libass/libx264. An optional background image and 4:3 or 16:9 profile can be selected. No audio argument produces a silent preview. Advanced effects, multiple scene assets and complex typography are deliberately left to replaceable renderers.

Run `python scripts/doctor.py` for local capabilities, `python -m unittest discover -s tests -v` for tests. No automatic model download, credential or external API call. See [backend guidance](skills/vocal-separation/references/backends.md) and [recognition choices](skills/lyrics-reconcile/references/recognition.md). CPU/GPU capability varies by model/runtime; model combinations are candidates, not pre-benchmarked rankings.

## Scope

Process only material provided or legitimately available to the user; confirm the requested use and respect recording/score licenses. This repository provides workflow methods and code, not a music or lyric sourcing service. No publishing automation or private service configuration. See [LICENSE](LICENSE). External tools and models retain their own licenses. The included reference scripts are deliberately small, not a replacement for listening or visual inspection.
