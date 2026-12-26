# Reference renderer
Python 3.10+. The script uses the standard library for JSON validation and SRT/VTT/ASS. PPTX requires `python-pptx`. MP4 requires FFmpeg with libass and libx264. No assets or model weights are fetched.

- `python scripts/render.py cues.json output.srt`
- `python scripts/render.py cues.json output.ass --profile assets/classic-4x3.json`
- `python scripts/render.py cues.json output.pptx --profile assets/classic-16x9.json --background image.png`
- `python scripts/render.py cues.json output.mp4 --profile assets/classic-4x3.json --audio backing.wav`

Provide an image of the target ratio (PPTX stretches it; MP4 scales it); use matching image dimensions. No image defaults to black. The script exports static one/two-column blocks, not karaoke highlighting. ASS positions each line and preserves intentional wrapping; ensure font and line lengths fit. Profiles specify width, height (even pixel dimensions), font family, role_size, text_size, and line_gap (pixels). Role and text are placed centered in each column. The user may change the profile or select their own rendering engine.
PPTX includes blank interval slides and cue duration in notes; it is editable, not auto-advancing. MP4 preserves the supplied audio clock and refuses a duration discrepancy beyond 100ms; inspect encoding and alignment afterward. Without audio the MP4 is intentionally silent. SRT/VTT flatten columns with role names and lose visual positioning. The script is a baseline renderer, not a promise of fit for every language or font.
