from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.collection_schema import collection_record_from_dict
from tests.fixtures_collection import record_dict

NO_DATA = "NO HUMAN DATA WAS COLLECTED."


class UnicodeAndGateTests(unittest.TestCase):
    def test_burmese_and_latin_roundtrip(self) -> None:
        rec = collection_record_from_dict(
            record_dict(raw_myanglish="sa pi lar", intended_burmese=["စားပြီးလား"])
        )
        self.assertIn("စား", rec.intended_burmese[0])
        self.assertEqual(rec.raw_myanglish, "sa pi lar")

    def test_dashboard_without_store(self) -> None:
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        completed = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "collection_dashboard.py"),
                "--store",
                str(ROOT / "collection" / "var" / "missing" / "none.jsonl"),
            ],
            cwd=str(REPO),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(completed.stdout.strip(), NO_DATA)

    def test_phase_a_baseline_gate_still_exact(self) -> None:
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        completed = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "evaluate_engine_baseline.py")],
            cwd=str(REPO),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
        )
        self.assertEqual(completed.returncode, 0)
        self.assertEqual(
            completed.stdout.strip(),
            "NO DATASET AVAILABLE — evaluation not run.",
        )


if __name__ == "__main__":
    unittest.main()
