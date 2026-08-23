#!/usr/bin/env python3
"""Quality-control scan. Flags rows; does not delete them."""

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
from myanglishnorm.qc import qc_collection, qc_examples
from myanglishnorm.store import CollectionStore


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store", type=Path)
    parser.add_argument("--examples", type=Path)
    parser.add_argument("--require-gold", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    if args.store:
        if not args.store.exists() or args.store.stat().st_size == 0:
            print(NO_HUMAN_DATA)
            return 0
        report = qc_collection(CollectionStore(args.store).records())
    elif args.examples:
        if not args.examples.exists() or args.examples.stat().st_size == 0:
            print(NO_HUMAN_DATA)
            return 0
        report = qc_examples(load_examples(args.examples), require_gold=args.require_gold)
    else:
        print(NO_HUMAN_DATA)
        return 0
    text = json.dumps(report.to_dict(), indent=2, ensure_ascii=False)
    print(text)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    return 1 if report.fail_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
