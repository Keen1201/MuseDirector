import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Examples(unittest.TestCase):
    def test_all_plans(self):
        for path in (ROOT / 'examples').glob('*.json'):
            with self.subTest(plan=path.name):
                result = subprocess.check_output(
                    [sys.executable, ROOT / 'skills/muse-director/scripts/plan.py', path],
                    text=True)
                if path.with_suffix('.md').exists():
                    self.assertEqual(result, path.with_suffix('.md').read_text())
                self.assertEqual(result.count('## '), len(json.loads(path.read_text())['shots']))
