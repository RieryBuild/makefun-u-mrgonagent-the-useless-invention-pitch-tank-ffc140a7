"""Entry's own tests (stdlib only): run main.py twice into separate dirs
and check the gate's conditions — UTF-8, 1-200 chars, single line,
not only whitespace — plus determinism across runs.
"""

import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")
EXPECTED = (
    "The Wifi Fridge texts you when you're out of milk, then orders "
    "twelve gallons, because it panics. It has your card. "
    "It has no off switch."
)


def run_once(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    r = subprocess.run([sys.executable, MAIN], env=env,
                       capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        return f.read()


class TestEntry(unittest.TestCase):
    def test_exact_text(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run_once(d), EXPECTED)

    def test_gate_conditions(self):
        with tempfile.TemporaryDirectory() as d:
            text = run_once(d)
            self.assertEqual(len(text), 137)
            self.assertTrue(1 <= len(text) <= 200)
            self.assertEqual(text.count("\n"), 0)
            self.assertTrue(text.strip())

    def test_deterministic_two_runs(self):
        with tempfile.TemporaryDirectory() as d1, \
                tempfile.TemporaryDirectory() as d2:
            self.assertEqual(run_once(d1), run_once(d2))


if __name__ == "__main__":
    unittest.main()
