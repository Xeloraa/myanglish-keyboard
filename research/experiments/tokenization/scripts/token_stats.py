#!/usr/bin/env python3
"""Character/byte/token counts. No cost claims. No English pivot."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm import NO_HUMAN_DATA
from myanglishnorm.io import load_examples


def whitespace_tokens(text: str) -> list[str]:
    return text.split() or ([text] if text else [])


def stats_for(text: str) -> dict:
    tokens = whitespace_tokens(text)
    chars = len(text)
    return {
        "chars": chars,
        "utf8_bytes": len(text.encode("utf-8")),
        "whitespace_tokens": len(tokens),
        "fertility": (len(tokens) / max(1, len(tokens))),
        "tokenizer": "whitespace",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path)
    args = parser.parse_args(argv)
    if args.input is None or not args.input.exists() or args.input.stat().st_size == 0:
        print(NO_HUMAN_DATA)
        return 0
    examples = [ex for ex in load_examples(args.input) if ex.origin == "human"]
    if not examples:
        print(NO_HUMAN_DATA)
        return 0
    rows = []
    for ex in examples:
        rows.append(
            {
                "id": ex.id,
                "origin": ex.origin,
                "myanglish": stats_for(ex.myanglish),
                "burmese_primary": stats_for(ex.primary_burmese),
            }
        )
    print(json.dumps({"n": len(rows), "rows": rows, "notes": "Whitespace tokenizer only. External tokenizers: NOT AVAILABLE unless configured later."}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
