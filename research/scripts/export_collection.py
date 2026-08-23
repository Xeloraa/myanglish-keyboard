#!/usr/bin/env python3
"""Export helpers: raw copy, unannotated example candidate, public sanitize."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.export import collection_to_unannotated_example
from myanglishnorm.io import write_examples
from myanglishnorm.store import CollectionStore

NO_DATA = "NO HUMAN DATA WAS COLLECTED."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store", type=Path, required=True)
    parser.add_argument("--kind", choices=["raw", "annotation_candidate"], required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if not args.store.exists() or args.store.stat().st_size == 0:
        print(NO_DATA)
        return 0
    records = CollectionStore(args.store).records()
    if args.kind == "raw":
        text = args.store.read_text(encoding="utf-8")
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print(f"copied {len(records)} raw rows")
        return 0
    examples = [collection_to_unannotated_example(rec) for rec in records if rec.consent.research_use]
    write_examples(args.out, examples)
    print(f"wrote {len(examples)} unannotated candidates (not gold)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
