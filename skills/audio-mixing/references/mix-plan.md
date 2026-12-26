# Minimal deterministic mixer plan
Paths are relative to the JSON unless absolute. Gain is linear amplitude (0 = silent, 1 = unchanged). Each envelope is a sorted list of [time_ms, gain] points, interpolated linearly, held constant outside the range. Omit it for constant gain. All sources must be aligned uncompressed 16-/24-bit PCM WAV with equal channels, rate and frame count. Output is 24-bit PCM WAV.

    {
      "tracks": [
        {"path": "instrumental.wav", "gain": 0.8},
        {"path": "backing.wav", "gain": 0.8,
         "envelope": [[0,0],[1000,0],[1025,1],[3050,1],[3100,0]]}
      ]
    }

The envelope above is illustrative, not a default. Determine endpoints from vocal sounds. Avoid broad gates that destroy overlapping backing. For professional mixing, use an installed DAW or FFmpeg with equivalent gain curves and inspect actual waveforms. A clipping error is a reason to adjust the mix globally, not to silently clamp signal.
