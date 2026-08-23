#!/usr/bin/env python3
"""Evaluate the current engine on frozen/gold human data only.

Does not change the ranker. Does not treat fixtures as human data.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.engine_adapter import print_no_dataset, run_engine_adapter
from myanglishnorm.failure_analysis import analyze_failures, failures_to_public_dicts
from myanglishnorm.io import load_examples
from myanglishnorm.metrics import evaluate, report_to_dict


def _load_gold(path: Path):
    if not path.exists():
        return []
    if path.is_dir():
        examples = []
        for item in sorted(path.glob("*.jsonl")):
            examples.extend(load_examples(item))
        return examples
    if path.stat().st_size == 0:
        return []
    return load_examples(path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, default=ROOT / "data" / "human" / "gold")
    parser.add_argument("--work-dir", type=Path, default=ROOT / "output" / "gold_baseline")
    args = parser.parse_args(argv)
    examples = [ex for ex in _load_gold(args.gold) if ex.origin == "human" and ex.pipeline_status in {"", "gold"}]
    if not examples:
        print(NO_HUMAN_DATA)
        print_no_dataset()
        return 0
    if any(ex.origin != "human" for ex in examples):
        print("Refusing non-human gold.", file=sys.stderr)
        return 2
    predictions = run_engine_adapter(examples, args.work_dir)
    report = evaluate(examples, predictions)
    payload = report_to_dict(report)
    payload["oov_failure_rate"] = report.oov_rate
    payload["ranking_failure_rate"] = report.ranking_failure_rate
    payload["lexicon_failure_rate"] = report.oov_rate
    payload["official_benchmark"] = False
    payload["notes"] = "Gold-set engine probe. Not a published result unless a frozen human version is cited."
    payload["failures"] = failures_to_public_dicts(analyze_failures(examples, predictions))
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
