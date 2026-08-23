#!/usr/bin/env python3
"""Validate MyanglishNorm JSONL against schema 1.0.0."""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.io import load_examples
from myanglishnorm.schema import SchemaError


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args(argv)

    total = 0
    origins: Counter[str] = Counter()
    errors: list[str] = []
    for path in args.paths:
        try:
            examples = load_examples(path)
        except (OSError, ValueError, SchemaError) as exc:
            errors.append(f"{path}: {exc}")
            continue
        total += len(examples)
        for example in examples:
            origins[example.origin] += 1
            if path.parent.name in {"human", "synthetic", "external", "generated", "test_only"}:
                expected = "test_only" if path.parent.name == "test_only" else path.parent.name
                if example.origin != expected:
                    errors.append(
                        f"{path}:{example.id}: origin={example.origin} does not match directory {path.parent.name}"
                    )

    if errors:
        for item in errors:
            print(item, file=sys.stderr)
        return 1
    print(f"ok {total} examples {dict(origins)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
