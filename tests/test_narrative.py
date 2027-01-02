import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/narrative-mv"
CLI = SKILL / "scripts/validate_plan.py"
EXAMPLE = SKILL / "assets/example-shot-plan.json"
spec = importlib.util.spec_from_file_location("plan_validator", CLI)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class NarrativeTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_exact_clock_and_ties(self):
        self.assertEqual(validator.total_frames(144001, 48000, 24, 1), 73)
        self.assertEqual(validator.total_frames(144000, 48000, 24, 1), 72)
        self.assertEqual(validator.total_frames(48000, 48000, 30000, 1001), 30)
        self.assertEqual(validator.nearest_frame(1000, 48000, 24, 1), 1)
        self.assertEqual(validator.nearest_frame(999, 48000, 24, 1), 0)
        self.assertEqual(validator.validate(self.plan),
                         {"frames": 73, "shots": 3, "unique_assets": 2})

    def test_invalid_partitions(self):
        edits = [
            lambda d: d["shots"][0].update(start_frame=1),
            lambda d: d["shots"][1].update(start_frame=25),
            lambda d: d["shots"][1].update(start_frame=23),
            lambda d: d["shots"][-1].update(end_frame=72),
            lambda d: d["shots"][-1].update(end_frame=74),
            lambda d: d["shots"][0].update(end_frame=0),
            lambda d: d["shots"][1].update(id="opening"),
            lambda d: d["shots"][-1].pop("reuse_reason"),
            lambda d: d["shots"][-1].update(objective=" "),
            lambda d: d.update(sample_rate=0),
            lambda d: d.update(fps_num=True),
            lambda d: d.update(duration_samples=144001.0),
        ]
        for i, edit in enumerate(edits):
            with self.subTest(i=i):
                d = copy.deepcopy(self.plan)
                edit(d)
                with self.assertRaises(ValueError):
                    validator.validate(d)

    def test_motion_constraints(self):
        shot = self.plan["shots"][1]
        shot.update(kind="motion", movement="directional", playback="once")
        validator.validate(self.plan)
        for mode in ("loop", "pingpong"):
            shot["playback"] = mode
            with self.assertRaises(ValueError):
                validator.validate(self.plan)
            shot["movement"] = "cyclic"
            validator.validate(self.plan)
            shot["movement"] = "directional"

    def test_independent_install_and_cli(self):
        with tempfile.TemporaryDirectory(prefix="shot plan ") as td:
            dest = Path(td) / "skills"
            subprocess.run([sys.executable, str(ROOT / "scripts/install.py"),
                            "--dest", str(dest), "--skill", "narrative-mv",
                            "--skill", "visual-asset-generation"], check=True,
                           capture_output=True)
            installed = dest / "narrative-mv"
            self.assertTrue((installed / "references/motion-and-transitions.md").is_file())
            self.assertTrue((installed / "references/shot-direction.md").is_file())
            self.assertTrue((dest / "visual-asset-generation/references/asset-checklist.md").is_file())
            result = subprocess.run([sys.executable, str(installed / "scripts/validate_plan.py"),
                                     str(installed / "assets/example-shot-plan.json")],
                                    check=True, cwd=td, capture_output=True, text=True)
            self.assertEqual(json.loads(result.stdout)["frames"], 73)
            bad = Path(td) / "bad.json"
            self.plan["shots"].pop()
            bad.write_text(json.dumps(self.plan), encoding="utf-8")
            result = subprocess.run([sys.executable, str(installed / "scripts/validate_plan.py"),
                                    str(bad)], cwd=td, capture_output=True)
            self.assertNotEqual(result.returncode, 0)

if __name__ == "__main__":
    unittest.main()
