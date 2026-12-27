from copy import deepcopy
import json
import sys
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/muse-director/scripts"))
from plan import export, render, revisions


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "examples/coffee.json").read_text())

    def test_example_with_cut(self):
        result = render(self.data)
        self.assertEqual(result.count(self.data["subject"]), 3)
        self.assertIn("9–12s", result)
        self.assertEqual(result + "\n", (ROOT / "examples/coffee.md").read_text())

    def test_total(self):
        self.data["seconds"] = 13
        with self.assertRaisesRegex(ValueError, "12s, expected 13s"):
            render(self.data)

    def test_continuity(self):
        self.data["shots"][1]["start"] = "An empty glass."
        with self.assertRaisesRegex(ValueError, "shot 2: start"):
            render(self.data)

    def test_duration(self):
        for value in (True, 0, -1, 1.1, "3"):
            self.data["shots"][0]["seconds"] = value
            with self.assertRaisesRegex(ValueError, "invalid seconds"):
                render(self.data)

    def test_missing_camera(self):
        self.data["shots"][0]["camera"] = " "
        with self.assertRaisesRegex(ValueError, "missing camera"):
            render(self.data)

    def test_ratio(self):
        self.data["ratio"] = "9:0"
        with self.assertRaisesRegex(ValueError, "invalid ratio"):
            render(self.data)

    def test_export_plain_prompts(self):
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / "prompts"
            export(self.data, dest)
            files = sorted(dest.iterdir())
            self.assertEqual([f.name for f in files], ["shot-01.txt", "shot-02.txt", "shot-03.txt"])
            for file, shot in zip(files, self.data["shots"]):
                prompt = file.read_text()
                self.assertIn(shot["action"], prompt)
                self.assertIn(self.data["subject"], prompt)
                self.assertNotIn(shot["title"], prompt)

    def test_export_preserves_existing_directory(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(FileExistsError):
                export(self.data, Path(tmp))
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_invalid_export_creates_no_files(self):
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / "prompts"
            self.data["seconds"] = 6
            with self.assertRaises(ValueError):
                export(self.data, dest)
            self.assertFalse(dest.exists())

    def test_only_camera_revision(self):
        old = deepcopy(self.data)
        self.data["shots"][1]["camera"] = "Locked shot."
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / "new"
            self.assertEqual(export(self.data, dest, old), 1)
            self.assertEqual([f.name for f in dest.iterdir()], ["shot-02.txt"])
            self.assertIn("Locked shot.", (dest / "shot-02.txt").read_text())

    def test_title_change_has_no_render_cost(self):
        old = deepcopy(self.data)
        self.data["shots"][0]["title"] = "改名"
        with TemporaryDirectory() as tmp:
            dest = Path(tmp) / "new"
            self.assertEqual(export(self.data, dest, old), 0)
            self.assertFalse(dest.exists())

    def test_reordered_cut(self):
        old = deepcopy(self.data)
        shots = self.data["shots"]
        shots.insert(0, shots.pop())
        shots[1]["join"] = "cut"
        self.assertEqual([old_id for _, _, old_id in revisions(self.data, old)], [3, 1, 2])

    def test_subject_change_affects_every_shot(self):
        old = deepcopy(self.data)
        self.data["subject"] = "Iced tea."
        self.assertTrue(all(i is None for _, _, i in revisions(self.data, old)))
