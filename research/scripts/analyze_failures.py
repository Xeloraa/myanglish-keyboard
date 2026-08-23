#!/usr/bin/env python3
"""Bucket engine failures on a gold file. No participant identifiers."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.engine_adapter import print_no_dataset, run_engine_adapter
from myanglishnorm.failure_analysis import analyze_failures, failures_to_markdown, failures_to_public_dicts
from myanglishnorm.io import load_examples


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--work-dir", type=Path, default=ROOT / "output" / "failure_analysis")
    args = parser.parse_args(argv)
    if not args.gold.exists() or (args.gold.is_file() and args.gold.stat().st_size == 0):
        print(NO_HUMAN_DATA)
        print_no_dataset()
        return 0
    loaded = []
    if args.gold.is_dir():
        for item in sorted(args.gold.glob("*.jsonl")):
            loaded.extend(load_examples(item))
    else:
        loaded = load_examples(args.gold)
    examples = [ex for ex in loaded if ex.origin == "human"]
    if not examples:
        print(NO_HUMAN_DATA)
        return 0
    preds = run_engine_adapter(examples, args.work_dir)
    items = analyze_failures(examples, preds)
    payload = failures_to_public_dicts(items)
    args.work_dir.mkdir(parents=True, exist_ok=True)
    (ROOT / "output" / "failure_analysis.json").parent.mkdir(parents=True, exist_ok=True)
    (ROOT / "output" / "failure_analysis.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (args.work_dir / "failure_analysis.md").write_text(failures_to_markdown(items), encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
