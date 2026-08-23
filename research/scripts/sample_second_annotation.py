#!/usr/bin/env python3
"""Deterministic second-annotation sample. Blind: does not attach primary labels."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.io import iter_jsonl, write_jsonl
from myanglishnorm.sampling import SampledRow, SamplingConfig, select_double_annotation


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primary", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--rate", type=float, default=0.10)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--oversample-ambiguous", action="store_true")
    parser.add_argument("--oversample-oov", action="store_true")
    parser.add_argument("--oversample-short", action="store_true")
    args = parser.parse_args(argv)
    if not args.primary.exists() or args.primary.stat().st_size == 0:
        print(NO_HUMAN_DATA)
        return 0
    rows = []
    by_id = {}
    for raw in iter_jsonl(args.primary):
        rid = str(raw.get("raw_record_id") or raw.get("id"))
        mya = str(raw.get("raw_myanglish") or raw.get("myanglish") or "")
        rows.append(
            SampledRow(
                record_id=rid,
                ambiguous=bool(raw.get("is_ambiguous")),
                oov=bool(raw.get("is_oov")),
                short=len(mya.strip()) <= 4,
            )
        )
        # Blind packet: no references or decisions.
        by_id[rid] = {
            "raw_record_id": rid,
            "raw_myanglish": raw.get("raw_myanglish") or raw.get("myanglish"),
            "context": raw.get("context", ""),
            "task_id": raw.get("task_id", ""),
            "task_type": raw.get("task_type", ""),
            "category": raw.get("category", ""),
            "sampling_outcome": "sampled",
            "round": "secondary",
            "origin": raw.get("origin", ""),
        }
    chosen = select_double_annotation(
        rows,
        SamplingConfig(
            rate=args.rate,
            seed=args.seed,
            oversample_ambiguous=args.oversample_ambiguous,
            oversample_oov=args.oversample_oov,
            oversample_short=args.oversample_short,
        ),
    )
    write_jsonl(args.out, (by_id[i] for i in chosen if i in by_id))
    print(json.dumps({"sampled": len(chosen), "seed": args.seed, "rate": args.rate, "blind": True}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
