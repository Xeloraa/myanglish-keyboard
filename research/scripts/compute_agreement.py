#!/usr/bin/env python3
"""Inter-annotator agreement. Prints a gate message when no annotations exist."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_AGREEMENT_DATA
from myanglishnorm.agreement import pairwise_agreement
from myanglishnorm.annotation import annotation_from_dict
from myanglishnorm.io import iter_jsonl


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primary", type=Path)
    parser.add_argument("--secondary", type=Path)
    args = parser.parse_args(argv)
    if not args.primary or not args.secondary:
        print(NO_AGREEMENT_DATA)
        return 0
    if not args.primary.exists() or not args.secondary.exists():
        print(NO_AGREEMENT_DATA)
        return 0
    if args.primary.stat().st_size == 0 or args.secondary.stat().st_size == 0:
        print(NO_AGREEMENT_DATA)
        return 0
    primary = [annotation_from_dict(row) for row in iter_jsonl(args.primary)]
    secondary = [annotation_from_dict(row) for row in iter_jsonl(args.secondary)]
    try:
        report = pairwise_agreement(primary, secondary)
    except ValueError as exc:
        print(str(exc))
        return 0
    print(
        json.dumps(
            {
                "n_pairs": report.n_pairs,
                "exact_set_agreement": report.exact_set_agreement,
                "mean_jaccard": report.mean_jaccard,
                "mean_char_similarity": report.mean_char_similarity,
                "status_agreement": report.status_agreement,
                "ambiguity_agreement": report.ambiguity_agreement,
                "phenomenon_jaccard": report.phenomenon_jaccard,
                "kappa_status_secondary": report.kappa_status,
                "kappa_ambiguity_secondary": report.kappa_ambiguity,
                "notes": report.notes,
                "official_result": False,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
