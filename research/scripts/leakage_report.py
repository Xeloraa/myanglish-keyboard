#!/usr/bin/env python3
"""Print a human-readable split leakage report. Does not drop rows."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.io import load_examples
from myanglishnorm.leakage import classify_split_item, report_split_leakage
from myanglishnorm.splits import apply_named_split


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--kind", default="unseen_word")
    parser.add_argument("--group-by", default=None)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    if not args.input.exists() or args.input.stat().st_size == 0:
        print(NO_HUMAN_DATA)
        return 0
    examples = load_examples(args.input)
    if any(ex.origin != "human" for ex in examples):
        print("Refusing leakage report on non-human rows. Use test scripts for fixtures.", file=sys.stderr)
        print(NO_HUMAN_DATA)
        return 2
    split = apply_named_split(examples, kind=args.kind, seed=args.seed, group_by=args.group_by)
    report = report_split_leakage(split)
    payload = report.to_dict()
    payload["item_classes"] = {
        ex.id: classify_split_item(ex, split.train) for ex in split.test
    }
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    print(text)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
