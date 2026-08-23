#!/usr/bin/env python3
"""Compare primary vs secondary overlays. Distinguishes multi-reference from conflict."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_AGREEMENT_DATA, NO_HUMAN_DATA
from myanglishnorm.agreement import references_disagree
from myanglishnorm.annotation import annotation_from_dict
from myanglishnorm.io import iter_jsonl, write_jsonl


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primary", type=Path, required=True)
    parser.add_argument("--secondary", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if not args.primary.exists() or not args.secondary.exists():
        print(NO_HUMAN_DATA)
        return 0
    if args.primary.stat().st_size == 0 or args.secondary.stat().st_size == 0:
        print(NO_AGREEMENT_DATA)
        return 0
    primary = {rec.raw_record_id: rec for rec in (annotation_from_dict(r) for r in iter_jsonl(args.primary))}
    rows = []
    for raw in iter_jsonl(args.secondary):
        sec = annotation_from_dict(raw)
        pri = primary.get(sec.raw_record_id)
        if pri is None:
            continue
        if references_disagree(pri, sec) or pri.ambiguity_class != sec.ambiguity_class:
            rows.append(
                {
                    "raw_record_id": sec.raw_record_id,
                    "pipeline_status": "disagreement",
                    "primary_refs": pri.target_references or [x.get("burmese") if isinstance(x, dict) else x for x in pri.references],
                    "secondary_refs": sec.target_references or [x.get("burmese") if isinstance(x, dict) else x for x in sec.references],
                    "primary_ambiguity": pri.ambiguity_class,
                    "secondary_ambiguity": sec.ambiguity_class,
                    "multi_reference_not_conflict": pri.ambiguity_class == "multi_reference"
                    and not references_disagree(pri, sec),
                }
            )
    write_jsonl(args.out, rows)
    print(json.dumps({"disagreements": len(rows)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
