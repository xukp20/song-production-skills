import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
renderer=load("renderer","skills/subtitle-render/scripts/render.py")
mixer=load("mixer","skills/audio-mixing/scripts/mix_pcm.py")
fixture=ROOT/"examples/cues.json"
cli=ROOT/"skills/subtitle-render/scripts/render.py"

class CueTests(unittest.TestCase):
    def setUp(self): self.data=renderer.get_json(fixture)
    def test_valid_formats(self):
        renderer.validate(self.data)
        self.assertIn("00:00:00,100 --> 00:00:02,100",renderer.simple_subs(self.data))
        self.assertIn("WEBVTT",renderer.simple_subs(self.data,True))
        for name in ("classic-4x3.json","classic-16x9.json"):
            p=renderer.profile(renderer.get_json(cli.parents[1]/"assets"/name))
            text=renderer.ass(self.data,p)
            self.assertIn(f"PlayResX: {p['width']}",text)
            rows=list(renderer.positioned(self.data["cues"][1],p))
            self.assertLess(rows[0][0],p["width"]/2)
            self.assertGreater(rows[-1][0],p["width"]/2)
    def test_invalid(self):
        for change in ("overlap","duplicate","blank","negative","overflow"):
            d=renderer.get_json(fixture);c=d["cues"][1]
            if change=="overlap":c["start_ms"]=50
            elif change=="duplicate":c["id"]=d["cues"][0]["id"]
            elif change=="blank":c["columns"]=[{"lines":[]}]
            elif change=="negative":c["start_ms"]=-1
            elif change=="overflow":c["end_ms"]=5001
            with self.assertRaises(ValueError,msg=change):renderer.validate(d)
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as td:
            out=Path(td)/"out.srt";out.write_text("approved")
            r=subprocess.run([sys.executable,str(cli),str(fixture),str(out)],capture_output=True)
            self.assertNotEqual(r.returncode,0);self.assertEqual(out.read_text(),"approved")
    @unittest.skipUnless(importlib.util.find_spec("pptx"),"optional python-pptx")
    def test_editable_slides(self):
        from pptx import Presentation
        with tempfile.TemporaryDirectory() as td:
            for ratio in ("classic-4x3.json","classic-16x9.json"):
                output=Path(td)/(ratio+".pptx")
                p=renderer.profile(renderer.get_json(cli.parents[1]/"assets"/ratio))
                renderer.pptx(self.data,p,None,output);r=Presentation(output)
                self.assertAlmostEqual(r.slide_width/r.slide_height,p["width"]/p["height"],places=5)
                self.assertEqual(len(r.slides),5) # 2 cues + 3 blank gaps
                self.assertTrue(any(s.has_text_frame and "The room" in s.text for slide in r.slides for s in slide.shapes))

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"optional FFmpeg")
    def test_video(self):
        with tempfile.TemporaryDirectory() as td:
            output=Path(td)/"preview.mp4"
            d=renderer.get_json(fixture)
            p={"width":640,"height":480,"font":"sans-serif","text_size":22,"role_size":16,"line_gap":6,"safe_margin":.08}
            renderer.video(d,p,None,None,output)
            s=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(output)]))
            self.assertEqual((s["streams"][0]["width"],s["streams"][0]["height"]),(640,480))
            self.assertAlmostEqual(float(s["format"]["duration"]),5,places=1)

class MixTests(unittest.TestCase):
    def test_mix_and_clipping(self):
        with tempfile.TemporaryDirectory() as td:
            d=Path(td)
            for name in ("x.wav","y.wav"):
                # Constant non-musical diagnostic PCM; no copyrighted media.
                with wave.open(str(d/name),"wb") as f:
                    f.setparams((1,2,1000,0,"NONE","not compressed"))
                    f.writeframes((16384).to_bytes(2,"little",signed=True)*100)
            plan=d/"plan.json"
            plan.write_text(json.dumps({"tracks":[{"path":"x.wav","gain":0.5},{"path":"y.wav","gain":0.5,"envelope":[[0,0],[50,1],[99,0]]}]}))
            res=mixer.mix(plan,d/"out.wav")
            self.assertEqual(res["frames"],100)
            with wave.open(str(d/"out.wav"),"rb") as f:
                data=f.readframes(100);self.assertEqual(f.getsampwidth(),3)
            def sample(i):return int.from_bytes(data[i*3:(i+1)*3],"little",signed=True)/8388608
            self.assertAlmostEqual(sample(0),.25);self.assertAlmostEqual(sample(50),.5);self.assertAlmostEqual(sample(99),.25)
            plan.write_text(json.dumps({"tracks":[{"path":"x.wav","gain":3}]}))
            with self.assertRaises(ValueError):mixer.mix(plan,d/"clip.wav")
            self.assertFalse((d/"clip.wav").exists())

class InstallTests(unittest.TestCase):
    def test_dry_run_and_install(self):
        with tempfile.TemporaryDirectory(prefix="歌曲 test ") as td:
            dest=Path(td)/"skills"
            cmd=[sys.executable,str(ROOT/"scripts/install.py"),"--dest",str(dest),"--skill","subtitle-render"]
            env={**os.environ,"PYTHONIOENCODING":"cp1252"}
            subprocess.run([*cmd,"--dry-run"],check=True,capture_output=True,env=env)
            self.assertFalse(dest.exists())
            subprocess.run(cmd,check=True,capture_output=True,env=env)
            skill=dest/"subtitle-render"
            self.assertTrue((skill/"SKILL.md").exists())
            self.assertTrue((skill/"assets/classic-16x9.json").exists())
            unrelated=Path(td)/"unrelated";unrelated.mkdir()
            local_cues=unrelated/"歌词 sample.json";shutil.copyfile(fixture,local_cues)
            result=unrelated/"output sample.ass"
            subprocess.run([sys.executable,str(skill/"scripts/render.py"),str(local_cues),str(result)],cwd=unrelated,check=True,capture_output=True,env=env)
            self.assertIn("PlayResX: 1600",result.read_text(encoding="utf-8"))
            self.assertIn("房间很安静",result.read_text(encoding="utf-8"))
            r=subprocess.run(cmd,capture_output=True);self.assertNotEqual(r.returncode,0)

if __name__=="__main__":unittest.main()
