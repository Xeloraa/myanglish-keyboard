#!/usr/bin/env python3
"""Refuse contamination. Do not score official human test with synthetic labels."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_DATASET_MESSAGE
from myanglishnorm.engine_adapter import official_dataset_available, print_no_dataset
from myanglishnorm.envinfo import config_hash, environment_record
from myanglishnorm.io import load_examples


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--train", type=Path)
    parser.add_argument("--test", type=Path)
    args = parser.parse_args(argv)
    cfg = json.loads(args.config.read_text(encoding="utf-8"))
    print(json.dumps(environment_record(command="run_experiment.py", extra={"config_hash": config_hash(cfg)}), indent=2))
    if args.test is None or not args.test.exists() or args.test.stat().st_size == 0:
        if not official_dataset_available():
            print_no_dataset()
            return 0
    if args.train and args.train.exists() and args.train.stat().st_size:
        train = load_examples(args.train)
        if any(ex.origin == "human" for ex in train) and cfg.get("train_origin") == "synthetic":
            print("Refusing mixed train: config asks for synthetic train.", file=sys.stderr)
            return 2
        if any(ex.origin != "synthetic" for ex in train) and cfg.get("train_origin") == "synthetic":
            print("Train file is not purely origin=synthetic.", file=sys.stderr)
            return 2
    if args.test and args.test.exists() and args.test.stat().st_size:
        test = load_examples(args.test)
        if any(ex.origin != "human" for ex in test):
            print("Refusing non-human rows in the natural test set.", file=sys.stderr)
            return 2
        print(NO_DATASET_MESSAGE)
        print("Human test file was provided but official benchmark is not declared frozen. Not scoring.")
        return 0
    print(NO_DATASET_MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
