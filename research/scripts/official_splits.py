#!/usr/bin/env python3
"""Participant-blocked official splits plus a leakage JSON report."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.eligibility import eligible_for_official_test, eligible_for_train
from myanglishnorm.envinfo import environment_record
from myanglishnorm.io import load_examples, write_examples
from myanglishnorm.leakage import classify_split_item, report_split_leakage
from myanglishnorm.splits import apply_named_split, group_blocked_split


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--kind", default="unseen_word")
    parser.add_argument("--seed", type=int, default=13)
    args = parser.parse_args(argv)
    if not args.input.exists() or args.input.stat().st_size == 0:
        print(NO_HUMAN_DATA)
        return 0
    examples = [ex for ex in load_examples(args.input) if ex.origin == "human"]
    if not examples:
        print(NO_HUMAN_DATA)
        return 0
    train_pool = [ex for ex in examples if eligible_for_train(ex)]
    test_pool = [ex for ex in examples if eligible_for_official_test(ex)]
    if len({ex.participant_id for ex in train_pool if ex.participant_id}) < 2:
        print("INSUFFICIENT DATA FOR STATISTICAL COMPARISON.")
        print("Official splits require at least two consented gold participants.", file=sys.stderr)
        return 0
    split = apply_named_split(test_pool or train_pool, kind=args.kind, seed=args.seed)
    blocked = group_blocked_split(train_pool, group_by="participant", seed=args.seed)
    leak = report_split_leakage(blocked)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    write_examples(args.out_dir / "train.jsonl", blocked.train)
    write_examples(args.out_dir / "dev.jsonl", blocked.dev)
    write_examples(args.out_dir / "test.jsonl", blocked.test)
    payload = leak.to_dict()
    payload["item_classes"] = {ex.id: classify_split_item(ex, blocked.train) for ex in blocked.test}
    payload["environment"] = environment_record(command="official_splits.py", extra={"seed": args.seed, "kind": args.kind})
    payload["notes"] = (
        "Participant-blocked. Rows were not deleted because of leakage flags. "
        + payload.get("notes", "")
    )
    (args.out_dir / "leakage.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"train": len(blocked.train), "dev": len(blocked.dev), "test": len(blocked.test), "flags": leak.to_dict()["flag_count"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
