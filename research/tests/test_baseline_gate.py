from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
SCRIPT = ROOT / "scripts" / "evaluate_engine_baseline.py"
MESSAGE = "NO DATASET AVAILABLE — evaluation not run."


class BaselineGateTests(unittest.TestCase):
    def test_official_run_without_human_data(self) -> None:
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        completed = subprocess.run(
            [sys.executable, str(SCRIPT)],
            cwd=str(REPO),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout.strip(), MESSAGE)

    def test_refuses_test_only_as_official(self) -> None:
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        completed = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--input",
                str(ROOT / "data" / "test_only" / "examples.jsonl"),
            ],
            cwd=str(REPO),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
        )
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn(MESSAGE, completed.stdout)


if __name__ == "__main__":
    unittest.main()
