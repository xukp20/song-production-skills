#!/usr/bin/env python3
"""Copy selected independent skill folders into a user-selected directory."""
import argparse
from pathlib import Path
import shutil
import sys

def main():
    # Legacy Windows locales cannot encode every valid filesystem name.
    # Keep the real path for I/O; escape only unprintable console characters.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dest",required=True,type=Path)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--skill",action="append")
    g.add_argument("--all",action="store_true")
    p.add_argument("--dry-run",action="store_true")
    a=p.parse_args()
    root=Path(__file__).resolve().parents[1]/"skills"
    available={d.name:d for d in root.iterdir() if (d/"SKILL.md").is_file()}
    requested=sorted(available) if a.all else list(dict.fromkeys(a.skill))
    if not requested or any(n not in available for n in requested):
        p.error(f"choose from {', '.join(sorted(available))}")
    dest=a.dest.expanduser().resolve()
    if any((dest/n).exists() or (dest/n).is_symlink() for n in requested):
        p.error("one or more target skills already exist; refusing overwrite")
    for n in requested: print(f"{'Would install' if a.dry_run else 'Installing'} {n} -> {dest/n}")
    if a.dry_run:return
    dest.mkdir(parents=True,exist_ok=True)
    for n in requested:shutil.copytree(available[n],dest/n,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
if __name__=="__main__": main()
