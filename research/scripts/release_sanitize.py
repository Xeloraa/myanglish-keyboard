#!/usr/bin/env python3
"""Fail-closed public release export."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.io import iter_jsonl, load_examples, write_jsonl
from myanglishnorm.release import (
    RELEASE_DENIED,
    decide_example_release,
    require_release_dir_clean,
)
from myanglishnorm.schema import SchemaError

NO_DATA = "NO HUMAN DATA WAS COLLECTED."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, required=True, help="Annotated benchmark JSONL")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    require_release_dir_clean([str(args.gold), str(args.out)])
    if "raw" in Path(args.out).parts:
        print(f"{RELEASE_DENIED}: refusing to write into a raw path", file=sys.stderr)
        return 2
    if not args.gold.exists() or args.gold.stat().st_size == 0:
        print(NO_DATA)
        return 0
    try:
        examples = load_examples(args.gold)
    except (OSError, ValueError, SchemaError) as exc:
        print(f"{RELEASE_DENIED}: {exc}", file=sys.stderr)
        return 2
    released = []
    denied = 0
    for example in examples:
        decision = decide_example_release(example)
        if decision.allowed and decision.public_row:
            released.append(decision.public_row)
        else:
            denied += 1
    if examples and not released:
        print(f"{RELEASE_DENIED}: no rows were eligible", file=sys.stderr)
        return 2
    write_jsonl(args.out, released)
    print(json.dumps({"released": len(released), "denied": denied, "out": str(args.out)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
