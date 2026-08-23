"""Failure partition for ranked normalization output."""

from __future__ import annotations

from enum import Enum
from typing import Sequence
from unicodedata import normalize as u_normalize


class FailureKind(str, Enum):
    OOV_VOCABULARY = "oov_vocabulary"
    CANDIDATE_GENERATION = "candidate_generation"
    RANKING = "ranking"
    TOP1_SUCCESS = "top1_success"


def classify_failure(candidates: Sequence[str], references: Sequence[str]) -> FailureKind:
    gold = {u_normalize("NFC", item) for item in references}
    normalized = [u_normalize("NFC", item) for item in candidates]
    if not normalized:
        return FailureKind.OOV_VOCABULARY
    if gold.isdisjoint(normalized):
        return FailureKind.CANDIDATE_GENERATION
    if normalized[0] in gold:
        return FailureKind.TOP1_SUCCESS
    return FailureKind.RANKING
