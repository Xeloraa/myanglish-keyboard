#!/usr/bin/env python3
"""Engineering timings for research scripts. Not a paper result."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.io import load_examples
from myanglishnorm.metrics import evaluate
from myanglishnorm.schema import example_from_dict


def main() -> int:
    fixtures = ROOT / "data" / "test_only" / "examples.jsonl"
    t0 = time.perf_counter()
    examples = load_examples(fixtures) if fixtures.exists() else []
    load_ms = (time.perf_counter() - t0) * 1000
    preds = {ex.id: type("P", (), {"id": ex.id, "candidates": [ex.primary_burmese], "latency_ms": None})() for ex in examples}
    # use real Prediction
    from myanglishnorm.metrics import Prediction

    preds = {ex.id: Prediction(ex.id, [ex.primary_burmese]) for ex in examples}
    t1 = time.perf_counter()
    if examples:
        evaluate(examples, preds)
    eval_ms = (time.perf_counter() - t1) * 1000
    payload = {
        "notes": "Engineering only. Fixtures, not human data. Engine ranking unchanged.",
        "annotation_load_ms": load_ms,
        "evaluation_throughput_ms": eval_ms,
        "n_fixtures": len(examples),
        "ingestion_throughput": "NOT RUN",
        "memory": "unavailable",
        "engine_lookup_latency": "see evaluate_gold_baseline.py after human gold exists",
    }
    print(json.dumps(payload, indent=2))
    _ = example_from_dict
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
