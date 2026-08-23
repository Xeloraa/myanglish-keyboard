#!/usr/bin/env python3
"""Assemble gold candidates from raw + overlays. Never invents rows."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.annotation import annotation_from_dict
from myanglishnorm.eligibility import split_role
from myanglishnorm.export import apply_annotation
from myanglishnorm.io import iter_jsonl, write_examples
from myanglishnorm.pipeline import can_transition
from myanglishnorm.qc import qc_examples
from myanglishnorm.store import CollectionStore


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, required=True)
    parser.add_argument("--overlays", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if not args.raw.exists() or args.raw.stat().st_size == 0:
        print(NO_HUMAN_DATA)
        return 0
    if not args.overlays.exists() or args.overlays.stat().st_size == 0:
        print(NO_HUMAN_DATA)
        return 0
    records = {rec.id: rec for rec in CollectionStore(args.raw).records()}
    if any(rec.origin != "human" for rec in records.values()):
        print("Refusing non-human raw rows.", file=sys.stderr)
        return 2
    gold = []
    for raw in iter_jsonl(args.overlays):
        ann = annotation_from_dict(raw)
        rec = records.get(ann.raw_record_id)
        if rec is None:
            print(f"overlay {ann.id} has no raw row", file=sys.stderr)
            return 2
        if ann.pipeline_status == "gold" or (
            ann.pipeline_status in {"primary_annotated", "second_annotated", "adjudicated"}
            and can_transition(ann.pipeline_status, "gold", sampling_outcome=ann.sampling_outcome or "not_sampled")
        ):
            example = apply_annotation(rec, ann)
            if example.pipeline_status != "gold":
                example.pipeline_status = "gold"
            gold.append(example)
    if not gold:
        print(NO_HUMAN_DATA)
        return 0
    qc = qc_examples(gold, require_gold=True)
    write_examples(args.out, gold)
    print(
        json.dumps(
            {
                "n": len(gold),
                "qc_fail": qc.fail_count,
                "qc_flag": qc.flag_count,
                "roles": {ex.id: split_role(ex) for ex in gold},
                "notes": "Flags are not deletions. Review QC before freeze.",
            },
            indent=2,
        )
    )
    return 1 if qc.fail_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
