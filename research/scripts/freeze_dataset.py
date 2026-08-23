#!/usr/bin/env python3
"""Freeze a gold candidate. Refuses to overwrite an existing version directory."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.freeze import FreezeError, freeze_dataset
from myanglishnorm.io import load_examples
from myanglishnorm.qc import qc_examples


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--out-root", type=Path, default=ROOT / "data" / "human" / "frozen")
    args = parser.parse_args(argv)
    if not args.input.exists() or args.input.stat().st_size == 0:
        print(NO_HUMAN_DATA)
        return 0
    examples = load_examples(args.input)
    if not examples or any(ex.origin != "human" for ex in examples):
        print("Freeze requires origin=human rows only.", file=sys.stderr)
        print(NO_HUMAN_DATA)
        return 2
    qc = qc_examples(examples, require_gold=True)
    if qc.fail_count:
        print(f"QC FAIL count={qc.fail_count}. Not freezing.", file=sys.stderr)
        return 2
    dest = args.out_root / args.version
    try:
        manifest = freeze_dataset(
            examples,
            dest,
            version=args.version,
            annotation_counts={"n": len(examples)},
            pii_scan="FAIL" if qc.fail_count else ("FLAG" if qc.flag_count else "PASS"),
        )
    except FreezeError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(f"froze {manifest.row_count} rows hash={manifest.content_sha256} -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
