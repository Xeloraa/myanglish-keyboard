#!/usr/bin/env python3
"""Evaluate ranked predictions against a gold JSONL file."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.io import iter_jsonl, load_examples
from myanglishnorm.metrics import evaluate, predictions_from_rows, report_to_dict


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--pred", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)

    examples = load_examples(args.gold)
    predictions = predictions_from_rows(iter_jsonl(args.pred))
    missing = [ex.id for ex in examples if ex.id not in predictions]
    if missing:
        print(f"warning: {len(missing)} gold ids have no prediction", file=sys.stderr)

    report = evaluate(examples, predictions)
    payload = report_to_dict(report)
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    print(text)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
