"""Researcher-facing failure buckets. No participant identifiers in output."""

from __future__ import annotations

from dataclasses import dataclass

from .failures import FailureKind, classify_failure
from .metrics import Prediction
from .schema import Example


BUCKETS = (
    "oov",
    "wrong_candidate",
    "correct_candidate_ranked_too_low",
    "segmentation_error",
    "vowel_variation",
    "consonant_variation",
    "spacing",
    "code_switch",
    "ambiguity",
    "typo",
    "context_required",
    "phrase_failure",
    "unknown",
)


@dataclass
class FailureExample:
    example_id: str
    bucket: str
    myanglish: str
    references: list[str]
    top_candidates: list[str]
    phenomena: list[str]


def bucket_for(example: Example, prediction: Prediction | None) -> str:
    cands = prediction.candidates if prediction else []
    kind = classify_failure(cands, example.gold_strings)
    if kind == FailureKind.OOV_VOCABULARY:
        return "oov"
    if kind == FailureKind.RANKING:
        return "correct_candidate_ranked_too_low"
    if kind == FailureKind.CANDIDATE_GENERATION:
        if example.is_code_switched:
            return "code_switch"
        if example.is_ambiguous or example.ambiguity_class in {"ambiguous", "multi_reference"}:
            return "ambiguity"
        if " " in example.myanglish and any(" " not in ref for ref in example.gold_strings):
            return "spacing"
        if example.is_multiword or len(example.myanglish.split()) > 2:
            return "phrase_failure"
        labels = set(example.phenomena)
        if "typo" in labels:
            return "typo"
        if "vowel_variation" in labels:
            return "vowel_variation"
        if "consonant_variation" in labels:
            return "consonant_variation"
        if "syllable_boundary_variation" in labels:
            return "segmentation_error"
        return "wrong_candidate"
    if example.context and example.is_ambiguous:
        return "context_required"
    return "unknown"


def analyze_failures(
    examples: list[Example],
    predictions: dict[str, Prediction],
) -> list[FailureExample]:
    out = []
    for example in examples:
        pred = predictions.get(example.id)
        kind = classify_failure(pred.candidates if pred else [], example.gold_strings)
        if kind == FailureKind.TOP1_SUCCESS:
            continue
        out.append(
            FailureExample(
                example_id=example.id,
                bucket=bucket_for(example, pred),
                myanglish=example.myanglish,
                references=example.gold_strings,
                top_candidates=(pred.candidates[:5] if pred else []),
                phenomena=list(example.phenomena),
            )
        )
    return out


def failures_to_markdown(items: list[FailureExample]) -> str:
    lines = ["# Failure analysis", "", "Participant identifiers are omitted.", ""]
    if not items:
        lines.append("No incorrect predictions in this run.")
        return "\n".join(lines) + "\n"
    buckets: dict[str, int] = {}
    for item in items:
        buckets[item.bucket] = buckets.get(item.bucket, 0) + 1
    lines.append("## Counts")
    lines.append("")
    for key, n in sorted(buckets.items()):
        lines.append(f"- {key}: {n}")
    lines.append("")
    lines.append("## Examples")
    lines.append("")
    for item in items:
        lines.append(f"### {item.example_id} ({item.bucket})")
        lines.append("")
        lines.append(f"- Myanglish: `{item.myanglish}`")
        lines.append(f"- References: {item.references}")
        lines.append(f"- Top candidates: {item.top_candidates}")
        lines.append("")
    return "\n".join(lines)


def failures_to_public_dicts(items: list[FailureExample]) -> list[dict]:
    return [
        {
            "example_id": item.example_id,
            "bucket": item.bucket,
            "myanglish": item.myanglish,
            "references": item.references,
            "top_candidates": item.top_candidates,
            "phenomena": item.phenomena,
        }
        for item in items
    ]
