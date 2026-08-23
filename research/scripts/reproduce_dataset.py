#!/usr/bin/env python3
"""Explain what a dataset version can reproduce.

Manual annotation cannot be reconstructed from code alone.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--frozen-root", type=Path, default=ROOT / "data" / "human" / "frozen")
    args = parser.parse_args(argv)
    dest = args.frozen_root / args.version
    manifest_path = dest / "manifest.json"
    print("MyanglishNorm reproduce_dataset")
    print(f"Requested version: {args.version}")
    print("Can reproduce automatically: split generation, QC reports, leakage reports,")
    print("hashes, and metric scripts — given the same frozen JSONL and seeds.")
    print("Cannot reproduce: human judgments, adjudication choices, or participant typing.")
    if not manifest_path.exists():
        print(NO_HUMAN_DATA)
        print(f"No frozen manifest at {manifest_path}")
        return 0
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
