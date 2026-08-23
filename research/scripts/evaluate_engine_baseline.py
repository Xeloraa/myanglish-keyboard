#!/usr/bin/env python3
"""Evaluate the current Myanglish engine as a baseline.

Does not rewrite the ranker. Does not invent official results.

Without human data, prints exactly:
NO DATASET AVAILABLE — evaluation not run.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.engine_adapter import (
    HUMAN_DIR,
    official_dataset_available,
    print_no_dataset,
    run_engine_adapter,
)
from myanglishnorm.io import discover_jsonl, load_examples
from myanglishnorm.metrics import evaluate, report_to_dict


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Optional JSONL. Official runs use data/human/ only.",
    )
    parser.add_argument(
        "--allow-origin",
        default=None,
        help="Plumbing only. Required if --input is not human-collected.",
    )
    parser.add_argument("--work-dir", type=Path, default=ROOT / "output" / "engine_baseline")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)

    if args.input is None:
        if not official_dataset_available():
            print_no_dataset()
            return 0
        files = discover_jsonl(HUMAN_DIR)
        examples = []
        for path in files:
            examples.extend(load_examples(path))
        origin_note = "human"
    else:
        examples = load_examples(args.input)
        origins = {ex.origin for ex in examples}
        if origins != {"human"}:
            if args.allow_origin is None or origins != {args.allow_origin}:
                print(
                    "Refusing to run official baseline on non-human data. "
                    "Pass --allow-origin <origin> for plumbing tests only.",
                    file=sys.stderr,
                )
                print_no_dataset()
                return 2
            origin_note = args.allow_origin
        else:
            origin_note = "human"

    if not examples:
        print_no_dataset()
        return 0

    if origin_note == "human" and not official_dataset_available() and args.input is None:
        print_no_dataset()
        return 0

    predictions = run_engine_adapter(examples, args.work_dir)
    report = evaluate(examples, predictions)
    report.notes = (
        f"Current MyanglishEngine baseline. origin={origin_note}. "
        "Scores are not a published MyanglishNorm result unless origin=human "
        "on a frozen split."
    )
    payload = report_to_dict(report)
    payload["engine"] = "MyanglishEngine.suggest"
    payload["origin"] = origin_note
    payload["official_benchmark"] = origin_note == "human"
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    print(text)
    dest = args.out or (args.work_dir / "metrics.json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
