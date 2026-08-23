#!/usr/bin/env python3
"""Print what an experiment config can reproduce. Does not invent scores."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_DATASET_MESSAGE
from myanglishnorm.engine_adapter import official_dataset_available
from myanglishnorm.envinfo import config_hash, environment_record


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args(argv)
    cfg = json.loads(args.config.read_text(encoding="utf-8"))
    print(json.dumps(environment_record(command="reproduce_experiment.py", extra={"config_hash": config_hash(cfg), "config": cfg}), indent=2, ensure_ascii=False))
    print("Can reproduce: split generation, QC, leakage flags, hashes, metric scripts given the same frozen JSONL.")
    print("Cannot reproduce: human typing or adjudication.")
    if not official_dataset_available():
        print(NO_DATASET_MESSAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
