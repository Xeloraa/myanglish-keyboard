from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.engine_adapter import run_engine_adapter
from myanglishnorm.io import load_examples
from myanglishnorm.metrics import evaluate

FIXTURE = ROOT / "data" / "test_only" / "examples.jsonl"


class EngineAdapterPlumbingTests(unittest.TestCase):
    def test_adapter_returns_predictions_for_fixtures(self) -> None:
        examples = load_examples(FIXTURE)
        work = ROOT / "output" / "adapter_plumbing"
        predictions = run_engine_adapter(examples, work)
        self.assertEqual(set(predictions), {ex.id for ex in examples})
        for pred in predictions.values():
            self.assertGreaterEqual(len(pred.candidates), 0)
            self.assertIsNotNone(pred.latency_ms)
        report = evaluate(examples, predictions)
        self.assertEqual(report.n, len(examples))
        payload = {
            "n": report.n,
            "note": "Plumbing only. Not a MyanglishNorm benchmark result.",
        }
        (work / "plumbing_note.json").write_text(
            json.dumps(payload, indent=2) + "\n",
            encoding="utf-8",
        )
        self.assertTrue((work / "engine_predictions.jsonl").is_file())


if __name__ == "__main__":
    unittest.main()
