#!/usr/bin/env python3
"""Mix pre-aligned 16/24-bit PCM WAV files with user-defined gain envelopes."""
import argparse
import json
import math
import os
import tempfile
import wave
from bisect import bisect_right
from contextlib import ExitStack
from pathlib import Path

def number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def read_plan(plan):
    data = json.loads(plan.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("tracks"), list) or not data["tracks"]:
        raise ValueError("tracks must be a non-empty array")
    tracks = []
    for t in data["tracks"]:
        if not isinstance(t, dict) or not isinstance(t.get("path"), str):
            raise ValueError("track path required")
        gain = t.get("gain", 1)
        if not number(gain) or gain < 0:
            raise ValueError("gain must be finite and non-negative")
        points = t.get("envelope", [])
        if not isinstance(points, list):
            raise ValueError("invalid envelope")
        last = -1
        for p in points:
            if (not isinstance(p, list) or len(p) != 2 or
                type(p[0]) is not int or p[0] <= last or
                not number(p[1]) or p[1] < 0):
                raise ValueError("envelope requires strictly ascending nonnegative integer ms and finite nonnegative gains")
            last = p[0]
        tracks.append(((plan.parent / t["path"]).resolve(strict=True), float(gain), points))
    return tracks

def envelope(points, ms):
    if not points:
        return 1.0
    i = bisect_right(points, [ms, float("inf")])
    if not i:
        return points[0][1]
    if i == len(points):
        return points[-1][1]
    a, b = points[i-1], points[i]
    return a[1]+(b[1]-a[1])*(ms-a[0])/(b[0]-a[0])

def mix(plan, target):
    tracks = read_plan(plan)
    target = target.resolve()
    if target.exists():
        raise FileExistsError(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(suffix=".wav", dir=target.parent)
    os.close(fd)
    try:
        with ExitStack() as stack:
            inputs = [(stack.enter_context(wave.open(str(p), "rb")), gain, env) for p,gain,env in tracks]
            first = inputs[0][0]
            rate, channels, frames = first.getframerate(), first.getnchannels(), first.getnframes()
            for f, _, pts in inputs:
                if (f.getframerate(),f.getnchannels(),f.getnframes()) != (rate,channels,frames):
                    raise ValueError("source lengths, sample rates and channels must match")
                if f.getsampwidth() not in (2,3) or f.getcomptype() != "NONE":
                    raise ValueError("only 16/24-bit PCM WAV supported")
                if pts and pts[-1][0] * rate > frames * 1000:
                    raise ValueError("gain point extends past source duration")
            out = stack.enter_context(wave.open(tmp,"wb"))
            out.setnchannels(channels);out.setsampwidth(3);out.setframerate(rate)
            peak = 0.0
            for start in range(0,frames,4096):
                n=min(4096,frames-start)
                chunks=[(f.readframes(n),f.getsampwidth(),g,e) for f,g,e in inputs]
                if any(len(raw) != n*channels*w for raw,w,_,_ in chunks):
                    raise ValueError("truncated PCM input")
                result=bytearray()
                for i in range(n):
                    gains=[g * envelope(e,(start+i)*1000/rate) for _,_,g,e in chunks]
                    for c in range(channels):
                        idx=i*channels+c
                        value=sum(int.from_bytes(raw[idx*w:(idx+1)*w],"little",signed=True)/(2**(8*w-1))*g
                                  for (raw,w,_,_),g in zip(chunks,gains))
                        peak=max(peak,abs(value))
                        scaled=round(value*8388608)
                        if not -8388608 <= scaled <= 8388607:
                            raise ValueError(f"clipping at sample {start+i}; reduce gains")
                        result.extend(scaled.to_bytes(3,"little",signed=True))
                out.writeframesraw(result)
        # Reserve destination atomically instead of overwriting an existing artifact.
        with target.open("xb") as dest, open(tmp,"rb") as src:
            import shutil
            try:
                shutil.copyfileobj(src,dest)
            except BaseException:
                dest.close()
                target.unlink(missing_ok=True)
                raise
        return {"output": str(target), "sample_rate": rate, "channels": channels, "frames": frames, "peak": peak}
    finally:
        Path(tmp).unlink(missing_ok=True)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan",type=Path);p.add_argument("output",type=Path)
    args=p.parse_args()
    try: print(json.dumps(mix(args.plan.resolve(),args.output),indent=2))
    except (OSError,ValueError,wave.Error) as e: p.exit(1,f"Mix failed: {e}\n")
if __name__=="__main__": main()
