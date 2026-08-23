#!/usr/bin/env python3
"""Run available baselines. Unavailable systems are not scored as zero."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_DATASET_MESSAGE
from myanglishnorm.baselines import (
    NOT_AVAILABLE,
    char_ngram,
    dictionary_only,
    edit_distance,
    neural_interface,
    phonetic_similarity,
    transliteration_table,
)
from myanglishnorm.engine_adapter import official_dataset_available, print_no_dataset, run_engine_adapter
from myanglishnorm.io import load_examples
from myanglishnorm.metrics import evaluate, report_to_dict
from myanglishnorm.stats import INSUFFICIENT, MIN_N_CI, bootstrap_mean_ci


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, default=ROOT / "data" / "human" / "gold")
    parser.add_argument("--train", type=Path)
    parser.add_argument("--lexicon", type=Path)
    parser.add_argument("--romanization-table", type=Path, default=ROOT / "data" / "external" / "romanization" / "table.tsv")
    parser.add_argument("--neural-cmd", default="")
    parser.add_argument("--work-dir", type=Path, default=ROOT / "output" / "baselines")
    parser.add_argument("--official", action="store_true")
    args = parser.parse_args(argv)
    if args.official and not official_dataset_available():
        print_no_dataset()
        return 0
    examples = []
    if args.gold.exists():
        if args.gold.is_dir():
            for path in sorted(args.gold.glob("*.jsonl")):
                examples.extend(load_examples(path))
        elif args.gold.stat().st_size:
            examples.extend(load_examples(args.gold))
    examples = [ex for ex in examples if ex.origin == "human"]
    if not examples:
        print(NO_DATASET_MESSAGE)
        return 0
    train = []
    if args.train and args.train.exists() and args.train.stat().st_size:
        train = [ex for ex in load_examples(args.train) if ex.origin == "human"]
    lexicon = {}
    if args.lexicon and args.lexicon.exists():
        lexicon = json.loads(args.lexicon.read_text(encoding="utf-8"))
    results = [
        dictionary_only(examples, lexicon if isinstance(lexicon, dict) else {}),
        char_ngram(examples, train),
        edit_distance(examples, train),
        phonetic_similarity(examples, train),
        transliteration_table(examples, args.romanization_table),
        neural_interface(examples, args.neural_cmd or None),
    ]
    try:
        from myanglishnorm.baselines import engine_via

        results.append(engine_via(lambda rows: run_engine_adapter(rows, args.work_dir / "engine"), examples))
    except Exception as exc:
        results.append(type("R", (), {"name": "myanglish_engine", "available": False, "reason": str(exc), "predictions": {}})())

    payload = {"n": len(examples), "systems": []}
    for result in results:
        entry = {"name": result.name, "available": result.available, "reason": result.reason}
        if not result.available:
            entry["metrics"] = NOT_AVAILABLE
        else:
            report = evaluate(examples, result.predictions)
            entry["metrics"] = report_to_dict(report)
            ci = bootstrap_mean_ci([1.0 if result.predictions.get(ex.id) and result.predictions[ex.id].candidates[:1] == [ex.primary_burmese] else 0.0 for ex in examples])
            entry["em1_bootstrap"] = None if ci is None else {"mean": ci.mean, "low": ci.low, "high": ci.high, "n": ci.n}
            if ci is None:
                entry["em1_bootstrap"] = INSUFFICIENT if len(examples) < MIN_N_CI else None
        payload["systems"].append(entry)
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
