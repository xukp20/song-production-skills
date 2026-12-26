#!/usr/bin/env python3
"""Read-only local capability report; no installs or model downloads."""
import importlib.util
import json
import shutil
import subprocess
import sys

def feature(tool,args,needle):
    if not shutil.which(tool): return False
    result=subprocess.run([tool,*args],capture_output=True,text=True)
    return result.returncode==0 and needle in result.stdout
print(json.dumps({"python":sys.version.split()[0],
 "executables":{name:bool(shutil.which(name)) for name in ("ffmpeg","ffprobe","audio-separator","demucs","nvidia-smi")},
 "optional_modules":{name:importlib.util.find_spec(name) is not None for name in ("pptx","faster_whisper","whisperx","torch","audio_separator")},
 "ffmpeg_libass":feature("ffmpeg",["-hide_banner","-filters"]," ass "),
 "ffmpeg_libx264":feature("ffmpeg",["-hide_banner","-encoders"],"libx264"),
 "note":"Discovery is not a model or GPU compatibility test."},indent=2))
