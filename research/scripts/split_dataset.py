#!/usr/bin/env python3
"""Create leakage-aware MyanglishNorm splits."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from myanglishnorm.io import load_examples, write_examples
from myanglishnorm.splits import apply_named_split


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument(
        "--kind",
        default="all",
        choices=[
            "all",
            "seen_word_seen_spelling",
            "seen_word_unseen_spelling",
            "unseen_word",
            "group_blocked",
        ],
    )
    parser.add_argument(
        "--group-by",
        default=None,
        choices=["lemma", "annotator", "source", "collection", "speaker", "participant", "session"],
    )
    parser.add_argument("--seed", type=int, default=13)
    args = parser.parse_args(argv)

    examples = load_examples(args.input)
    kinds = (
        ["seen_word_seen_spelling", "seen_word_unseen_spelling", "unseen_word"]
        if args.kind == "all"
        else [args.kind]
    )
    if args.kind == "all" and args.group_by:
        kinds.append("group_blocked")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    manifests = []
    for kind in kinds:
        split = apply_named_split(
            examples,
            kind=kind,
            seed=args.seed,
            group_by=args.group_by,
        )
        dest = args.out_dir / split.kind.replace(":", "_")
        dest.mkdir(parents=True, exist_ok=True)
        write_examples(dest / "train.jsonl", split.train)
        write_examples(dest / "dev.jsonl", split.dev)
        write_examples(dest / "test.jsonl", split.test)
        manifest = {
            "kind": split.kind,
            "seed": args.seed,
            "group_by": args.group_by,
            "n_train": len(split.train),
            "n_dev": len(split.dev),
            "n_test": len(split.test),
            "notes": split.notes,
            "input": str(args.input),
        }
        (dest / "manifest.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        manifests.append(manifest)
        print(f"{split.kind}: train={len(split.train)} dev={len(split.dev)} test={len(split.test)}")

    (args.out_dir / "manifest.json").write_text(
        json.dumps(manifests, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
