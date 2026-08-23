#!/usr/bin/env python3
"""Print a truthful MyanglishNorm research status report."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.report import build_status, full_markdown_report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--human-dir", type=Path, default=ROOT / "data" / "human")
    parser.add_argument("--out", type=Path, default=ROOT / "output" / "RESEARCH_REPORT.md")
    args = parser.parse_args(argv)
    text = build_status(
        human_dir=args.human_dir,
        raw_dir=args.human_dir / "raw",
        gold_dir=args.human_dir / "gold",
        frozen_dir=args.human_dir / "frozen",
    )
    print(text, end="" if text.endswith("\n") else "\n")
    md = full_markdown_report(human_examples=0, gold_examples=0, participants=0)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(md, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
