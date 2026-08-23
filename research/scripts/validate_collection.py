#!/usr/bin/env python3
"""Validate a collection JSONL store."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.validate_collection import validate_release_tree, validate_store


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store", type=Path, required=True)
    parser.add_argument("--release-dir", type=Path)
    parser.add_argument("--raw-dir", type=Path)
    args = parser.parse_args(argv)
    report = validate_store(args.store)
    if args.release_dir:
        extra = validate_release_tree(
            args.release_dir,
            args.raw_dir or ROOT / "data" / "human" / "raw",
        )
        report.errors.extend(extra.errors)
        report.warnings.extend(extra.warnings)
    for warning in report.warnings:
        print("warning:", warning)
    if report.errors:
        for error in report.errors:
            print(error, file=sys.stderr)
        return 1
    print(f"ok {report.n} collection records")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
