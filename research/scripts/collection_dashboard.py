#!/usr/bin/env python3
"""Researcher dashboard. No identities, no accuracy scores."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.dashboard import stats_to_public_dict, summarize
from myanglishnorm.store import CollectionStore
from myanglishnorm.tasks import load_task_bank

NO_DATA = "NO HUMAN DATA WAS COLLECTED."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--store",
        type=Path,
        default=ROOT / "collection" / "var" / "development" / "submissions.jsonl",
    )
    args = parser.parse_args(argv)
    if not args.store.exists() or args.store.stat().st_size == 0:
        print(NO_DATA)
        return 0
    records = CollectionStore(args.store).records()
    if not records:
        print(NO_DATA)
        return 0
    tasks = load_task_bank(ROOT / "collection" / "tasks" / "task_bank.json")
    payload = stats_to_public_dict(summarize(records, [task.task_id for task in tasks]))
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
