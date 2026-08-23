#!/usr/bin/env python3
"""Copy an immutable snapshot into data/human/raw/. Never overwrites ids."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.collection_schema import collection_record_from_dict
from myanglishnorm.io import iter_jsonl
from myanglishnorm.store import ImmutabilityError, snapshot_copy

NO_DATA = "NO HUMAN DATA WAS COLLECTED."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument(
        "--dest",
        type=Path,
        default=ROOT / "data" / "human" / "raw" / "ingested.jsonl",
    )
    parser.add_argument("--allow-development", action="store_true")
    args = parser.parse_args(argv)
    if not args.source.exists() or args.source.stat().st_size == 0:
        print(NO_DATA)
        return 0
    for row in iter_jsonl(args.source):
        rec = collection_record_from_dict(row)
        if rec.environment != "production" and not args.allow_development:
            print("Refusing to ingest non-production store. Use --allow-development only for dry runs.", file=sys.stderr)
            return 2
        if rec.origin != "human":
            print("Refusing to ingest non-human origin into data/human/raw/.", file=sys.stderr)
            return 2
    try:
        added = snapshot_copy(args.source, args.dest)
    except ImmutabilityError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"added": added, "dest": str(args.dest)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
