import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class MuseBundleTests(unittest.TestCase):
    def test_standalone_bundle(self):
        base = ROOT / "skills/muse-director"
        files = {"SKILL.md": ROOT / "muse/muse-director/SKILL.md",
                 "LICENSE": base / "LICENSE"}
        files.update({"notices/" + p.name: p for p in (base / "notices").glob("*.txt")})
        with ZipFile(ROOT / "downloads/MuseDirector-Muse.zip") as archive:
            self.assertIsNone(archive.testzip())
            self.assertCountEqual(archive.namelist(), ["muse-director/" + name for name in files])
            for name, source in files.items():
                self.assertEqual(archive.read("muse-director/" + name), source.read_bytes())
