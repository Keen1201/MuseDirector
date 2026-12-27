import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/muse-director/scripts"))
from plan import render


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
