#!/usr/bin/env python3
"""Quality report for human rows only. Prints NO HUMAN DATA AVAILABLE if none."""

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
from myanglishnorm.quality import quality_from_examples, quality_from_records
from myanglishnorm.store import CollectionStore


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store", type=Path)
    parser.add_argument("--examples", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    if args.store:
        if not args.store.exists() or args.store.stat().st_size == 0:
            print(NO_HUMAN_DATA)
            return 0
        report = quality_from_records(CollectionStore(args.store).records())
    elif args.examples:
        if not args.examples.exists() or args.examples.stat().st_size == 0:
            print(NO_HUMAN_DATA)
            return 0
        report = quality_from_examples(load_examples(args.examples))
    else:
        raw = ROOT / "data" / "human" / "raw"
        gold = ROOT / "data" / "human" / "gold"
        recs = []
        if raw.is_dir():
            for path in sorted(raw.glob("*.jsonl")):
                recs.extend(CollectionStore(path).records())
        report = quality_from_records(recs) if recs else {"status": NO_HUMAN_DATA}
        if report.get("status") == NO_HUMAN_DATA and gold.is_dir():
            examples = []
            for path in sorted(gold.glob("*.jsonl")):
                examples.extend(load_examples(path))
            report = quality_from_examples(examples)
    if report.get("status") == NO_HUMAN_DATA:
        print(NO_HUMAN_DATA)
        return 0
    text = json.dumps(report, indent=2, ensure_ascii=False)
    print(text)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
