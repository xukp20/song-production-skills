#!/usr/bin/env python3
"""Report audio stream properties using an installed ffprobe."""
import argparse
import json
from pathlib import Path
import subprocess

def probe(path: Path) -> dict:
    path = path.resolve(strict=True)
    proc = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a",
                           "-show_streams", "-show_format", "-of", "json", str(path)],
                          capture_output=True, encoding="utf-8", check=True)
    data = json.loads(proc.stdout)
    if not data.get("streams"):
        raise ValueError(f"No audio stream: {path}")
    return {"path": str(path), "streams": data["streams"], "format": data.get("format", {})}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps([probe(p) for p in args.files], ensure_ascii=True, indent=2))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Probe failed: {exc}\n")

if __name__ == "__main__":
    main()
