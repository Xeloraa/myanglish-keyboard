#!/usr/bin/env python3
"""Production ingest: snapshot + QC flags. Never rewrites raw text."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.collection_schema import collection_record_from_dict
from myanglishnorm.io import iter_jsonl
from myanglishnorm.qc import qc_collection
from myanglishnorm.store import ImmutabilityError, snapshot_copy

SAFE_NAME = re.compile(r"^[A-Za-z0-9._-]+\.jsonl$")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--dest", type=Path, default=ROOT / "data" / "human" / "raw" / "ingested.jsonl")
    args = parser.parse_args(argv)
    if not SAFE_NAME.match(args.dest.name):
        print("Unsafe destination filename.", file=sys.stderr)
        return 2
    if not args.source.exists() or args.source.stat().st_size == 0:
        print(NO_HUMAN_DATA)
        return 0
    records = [collection_record_from_dict(row) for row in iter_jsonl(args.source)]
    if any(rec.origin != "human" or rec.environment != "production" for rec in records):
        print("Refusing non-human or non-production rows.", file=sys.stderr)
        return 2
    qc = qc_collection(records)
    try:
        added = snapshot_copy(args.source, args.dest)
    except ImmutabilityError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"added": added, "qc_fail": qc.fail_count, "qc_flag": qc.flag_count, "notes": "Raw text was copied, not edited."}))
    return 1 if qc.fail_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
