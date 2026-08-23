"""Truthful research status. Never invent counts from fixtures."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from . import NO_HUMAN_DATA
from .io import discover_jsonl, load_examples
from .store import CollectionStore

ZERO_REPORT = """MYANGLISHNORM RESEARCH STATUS
=============================

Human examples: 0
Gold examples: 0
Participants: 0
Annotated examples: 0
Agreement: NOT AVAILABLE
Benchmark: NOT RUN
Engine evaluation: NOT RUN

No scientific results are available.
"""


def _human_jsonl(directory: Path) -> list:
    examples = []
    for path in discover_jsonl(directory):
        for ex in load_examples(path):
            if ex.origin == "human":
                examples.append(ex)
    return examples


def _raw_human_count(raw_dir: Path) -> tuple[int, int]:
    if not raw_dir.is_dir():
        return 0, 0
    n = 0
    parts: set[str] = set()
    for path in sorted(raw_dir.glob("*.jsonl")):
        try:
            recs = CollectionStore(path).records()
        except Exception:
            continue
        for rec in recs:
            if rec.origin == "human" and rec.environment == "production":
                n += 1
                parts.add(rec.participant_id)
    return n, len(parts)


def build_status(
    *,
    human_dir: Path,
    raw_dir: Path,
    gold_dir: Path,
    frozen_dir: Path | None = None,
) -> str:
    raw_n, participants = _raw_human_count(raw_dir)
    gold = []
    if gold_dir.is_dir():
        for path in sorted(gold_dir.glob("*.jsonl")):
            gold.extend(ex for ex in load_examples(path) if ex.origin == "human")
    top_level = _human_jsonl(human_dir)
    annotated = [ex for ex in top_level + gold if ex.annotation_status not in {"", "unannotated"}]
    if raw_n == 0 and not gold and not top_level:
        return ZERO_REPORT
    cats = Counter(ex.task_type or "unknown" for ex in gold or top_level)
    amb = sum(1 for ex in (gold or top_level) if ex.is_ambiguous)
    oov = sum(1 for ex in (gold or top_level) if ex.is_oov)
    code = sum(1 for ex in (gold or top_level) if ex.is_code_switched)
    phen = Counter(label for ex in (gold or top_level) for label in ex.phenomena)
    n = len(gold or top_level)
    lines = [
        "MYANGLISHNORM RESEARCH STATUS",
        "=============================",
        "",
        f"Human examples: {raw_n or n}",
        f"Gold examples: {len(gold)}",
        f"Participants: {participants or len({ex.participant_id for ex in (gold or top_level) if ex.participant_id})}",
        f"Annotated examples: {len(annotated)}",
        "Agreement: NOT AVAILABLE" if len(gold) == 0 else "Agreement: see compute_agreement.py on real overlays",
        "Benchmark: NOT RUN",
        "Engine evaluation: NOT RUN",
        "",
        f"Category/task_type distribution: {dict(cats)}",
        f"Ambiguity rate: {(amb / n) if n else 0.0}",
        f"OOV rate: {(oov / n) if n else 0.0}",
        f"Code-switch rate: {(code / n) if n else 0.0}",
        f"Phenomenon counts: {dict(phen)}",
        "",
        "These counts exclude test_only fixtures.",
    ]
    if frozen_dir and frozen_dir.exists() and any(frozen_dir.iterdir()):
        lines.append(f"Frozen versions present under {frozen_dir}.")
    return "\n".join(lines) + "\n"


SECTIONS = (
    "Dataset overview",
    "Participant overview",
    "Data quality",
    "Leakage report",
    "Annotation agreement",
    "Gold dataset size",
    "Baseline systems",
    "Overall benchmark results",
    "Phenomenon results",
    "OOV analysis",
    "Failure analysis",
    "Latency",
    "Statistical comparisons",
    "Synthetic vs natural results",
    "Tokenization experiment",
    "Limitations",
    "Reproducibility",
    "Data/license status",
)


def full_markdown_report(*, human_examples: int, gold_examples: int, participants: int) -> str:
    lines = [
        "# MyanglishNorm research report",
        "",
        "This file is generated. It is not a published paper.",
        "",
    ]
    if human_examples == 0 and gold_examples == 0:
        lines.append("**Human examples: 0. Gold examples: 0. No scientific results are available.**")
        lines.append("")
        for i, title in enumerate(SECTIONS, start=1):
            lines.append(f"## {i}. {title}")
            lines.append("")
            if title == "Limitations":
                lines.append("No speaker data yet. Metrics, agreement, and baselines are NOT RUN.")
            elif title == "Reproducibility":
                lines.append("See `docs/EXPERIMENT_REPRODUCIBILITY.md`. Nothing empirical to reproduce.")
            elif title == "Data/license status":
                lines.append("No public human dump. Infrastructure is project-authored.")
            elif title == "Baseline systems":
                lines.append("Interfaces exist. Official scores: NOT RUN.")
            else:
                lines.append("NOT AVAILABLE" if "result" in title.lower() or title in {
                    "Overall benchmark results",
                    "Phenomenon results",
                    "Synthetic vs natural results",
                    "Annotation agreement",
                    "Leakage report",
                    "Failure analysis",
                    "OOV analysis",
                    "Latency",
                    "Statistical comparisons",
                    "Data quality",
                    "Participant overview",
                    "Dataset overview",
                    "Gold dataset size",
                    "Tokenization experiment",
                } else "NOT RUN")
            lines.append("")
        return "\n".join(lines)
    lines.append(f"Human examples: {human_examples}")
    lines.append(f"Gold examples: {gold_examples}")
    lines.append(f"Participants: {participants}")
    lines.append("")
    for i, title in enumerate(SECTIONS, start=1):
        lines.append(f"## {i}. {title}")
        lines.append("")
        lines.append("See companion scripts. Do not infer missing numbers.")
        lines.append("")
    _ = NO_HUMAN_DATA
    return "\n".join(lines)

