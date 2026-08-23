from __future__ import annotations

import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
NO_HUMAN = "NO HUMAN DATA AVAILABLE"
NO_DATASET = "NO DATASET AVAILABLE — evaluation not run."
INSUFFICIENT = "INSUFFICIENT DATA FOR STATISTICAL COMPARISON."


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


class PhaseDZeroTests(unittest.TestCase):
    def test_dataset_quality_zero(self) -> None:
        out = run_script(str(ROOT / "scripts" / "dataset_quality.py"))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout.strip(), NO_HUMAN)

    def test_official_eval_still_gated(self) -> None:
        out = run_script(str(ROOT / "scripts" / "evaluate_engine_baseline.py"))
        self.assertEqual(out.stdout.strip(), NO_DATASET)

    def test_run_baselines_official_gated(self) -> None:
        out = run_script(str(ROOT / "scripts" / "run_baselines.py"), "--official")
        self.assertEqual(out.stdout.strip(), NO_DATASET)

    def test_token_stats_zero(self) -> None:
        out = run_script(str(ROOT / "experiments" / "tokenization" / "scripts" / "token_stats.py"))
        self.assertIn(NO_HUMAN, out.stdout)

    def test_synthetic_experiment_gated(self) -> None:
        out = run_script(
            str(ROOT / "experiments" / "synthetic_vs_natural" / "scripts" / "run_experiment.py"),
            "--config",
            str(ROOT / "experiments" / "synthetic_vs_natural" / "configs" / "example.json"),
        )
        self.assertIn(NO_DATASET, out.stdout)

    def test_research_report_writes_placeholders(self) -> None:
        out = run_script(str(ROOT / "scripts" / "research_report.py"))
        self.assertIn("Human examples: 0", out.stdout)
        self.assertIn("No scientific results are available.", out.stdout)
        report = ROOT / "output" / "RESEARCH_REPORT.md"
        self.assertTrue(report.exists())
        text = report.read_text(encoding="utf-8")
        self.assertIn("NOT AVAILABLE", text)
        self.assertNotIn("0.00%", text)
