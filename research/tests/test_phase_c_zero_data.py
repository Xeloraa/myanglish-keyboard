from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
NO_HUMAN = "NO HUMAN DATA AVAILABLE"
NO_AGREE = "NO AGREEMENT DATA AVAILABLE"
NO_DATASET = "NO DATASET AVAILABLE — evaluation not run."


def run_script(*args: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    return subprocess.run(
        [sys.executable, *args],
        cwd=str(REPO),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )


class ZeroDataTests(unittest.TestCase):
    def test_research_report_zero(self) -> None:
        out = run_script(str(ROOT / "scripts" / "research_report.py"))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("Human examples: 0", out.stdout)
        self.assertIn("Gold examples: 0", out.stdout)
        self.assertIn("Participants: 0", out.stdout)
        self.assertIn("Agreement: NOT AVAILABLE", out.stdout)
        self.assertIn("Benchmark: NOT RUN", out.stdout)
        self.assertIn("Engine evaluation: NOT RUN", out.stdout)
        self.assertIn("No scientific results are available.", out.stdout)
        self.assertNotIn("0.00%", out.stdout)

    def test_agreement_gate(self) -> None:
        out = run_script(str(ROOT / "scripts" / "compute_agreement.py"))
        self.assertEqual(out.stdout.strip(), NO_AGREE)

    def test_reproduce_without_freeze(self) -> None:
        out = run_script(str(ROOT / "scripts" / "reproduce_dataset.py"), "--version", "9.9.9")
        self.assertEqual(out.returncode, 0)
        self.assertIn(NO_HUMAN, out.stdout)

    def test_qc_without_file(self) -> None:
        out = run_script(str(ROOT / "scripts" / "qc_dataset.py"))
        self.assertIn(NO_HUMAN, out.stdout)

    def test_gold_baseline_empty(self) -> None:
        out = run_script(str(ROOT / "scripts" / "evaluate_gold_baseline.py"))
        self.assertEqual(out.returncode, 0)
        self.assertIn(NO_HUMAN, out.stdout)
        self.assertIn(NO_DATASET, out.stdout)

    def test_official_eval_still_gated(self) -> None:
        out = run_script(str(ROOT / "scripts" / "evaluate_engine_baseline.py"))
        self.assertEqual(out.stdout.strip(), NO_DATASET)

    def test_fixtures_cannot_be_official_eval(self) -> None:
        out = run_script(
            str(ROOT / "scripts" / "evaluate_engine_baseline.py"),
            "--input",
            str(ROOT / "data" / "test_only" / "examples.jsonl"),
        )
        self.assertNotEqual(out.returncode, 0)
        self.assertIn(NO_DATASET, out.stdout)

    def test_leakage_refuses_fixtures(self) -> None:
        out = run_script(
            str(ROOT / "scripts" / "leakage_report.py"),
            "--input",
            str(ROOT / "data" / "test_only" / "examples.jsonl"),
        )
        self.assertNotEqual(out.returncode, 0)
        self.assertIn(NO_HUMAN, out.stdout)

    def test_freeze_refuses_empty(self) -> None:
        out = run_script(
            str(ROOT / "scripts" / "freeze_dataset.py"),
            "--input",
            str(ROOT / "data" / "human" / "gold" / "missing.jsonl"),
            "--version",
            "0.0.0",
        )
        self.assertEqual(out.returncode, 0)
        self.assertIn(NO_HUMAN, out.stdout)

    def test_failures_empty_gold(self) -> None:
        out = run_script(
            str(ROOT / "scripts" / "analyze_failures.py"),
            "--gold",
            str(ROOT / "data" / "human" / "gold"),
        )
        self.assertEqual(out.returncode, 0)
        self.assertIn(NO_HUMAN, out.stdout)
