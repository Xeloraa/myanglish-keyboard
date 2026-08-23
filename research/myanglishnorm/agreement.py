"""Agreement helpers for multi-reference normalization.

Cohen's kappa is secondary. The primary measures are exact reference-set
agreement and Jaccard. Do not invent scores when pairs are missing.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from unicodedata import normalize as u_normalize

from . import NO_AGREEMENT_DATA
from .annotation import AGREEMENT_UNAVAILABLE, AnnotationRecord
from .metrics import character_error_rate

# Kept for Phase B scripts; same gate text as Phase C.
AGREEMENT_DATA_UNAVAILABLE = NO_AGREEMENT_DATA


def _ref_set(record: AnnotationRecord) -> frozenset[str]:
    values = []
    for item in record.references:
        if isinstance(item, dict):
            values.append(u_normalize("NFC", str(item.get("burmese", ""))))
        else:
            values.append(u_normalize("NFC", str(item)))
    for item in record.normalized_references:
        values.append(u_normalize("NFC", item))
    return frozenset(v for v in values if v)


def _best_char_similarity(left: frozenset[str], right: frozenset[str]) -> float:
    if not left and not right:
        return 1.0
    if not left or not right:
        return 0.0
    best = 0.0
    for a in left:
        for b in right:
            best = max(best, 1.0 - character_error_rate(a, b))
    return best


def _cohen_kappa(pairs: list[tuple[str, str]]) -> float | None:
    """Secondary categorical kappa. None if a single label dominates or n<2."""
    if len(pairs) < 2:
        return None
    labels = sorted({item for pair in pairs for item in pair})
    if len(labels) < 2:
        return None
    index = {lab: i for i, lab in enumerate(labels)}
    n = len(pairs)
    matrix = [[0] * len(labels) for _ in labels]
    for a, b in pairs:
        matrix[index[a]][index[b]] += 1
    po = sum(matrix[i][i] for i in range(len(labels))) / n
    pa = [sum(row) / n for row in matrix]
    pb = [sum(matrix[r][c] for r in range(len(labels))) / n for c in range(len(labels))]
    pe = sum(a * b for a, b in zip(pa, pb))
    if pe >= 1:
        return None
    return (po - pe) / (1 - pe)


@dataclass
class PairAgreement:
    n_pairs: int
    exact_set_agreement: float
    mean_jaccard: float
    mean_char_similarity: float
    status_agreement: float
    ambiguity_agreement: float
    phenomenon_jaccard: float
    kappa_status: float | None
    kappa_ambiguity: float | None
    notes: str
    official_result: bool = False
    extra: dict = field(default_factory=dict)


def pairwise_agreement(
    primary: list[AnnotationRecord],
    secondary: list[AnnotationRecord],
) -> PairAgreement:
    if not primary or not secondary:
        raise ValueError(NO_AGREEMENT_DATA)
    second = {rec.raw_record_id: rec for rec in secondary}
    exact = []
    jaccards = []
    chars = []
    status = []
    amb = []
    phen = []
    status_pairs = []
    amb_pairs = []
    for rec in primary:
        other = second.get(rec.raw_record_id)
        if other is None:
            continue
        a = _ref_set(rec)
        b = _ref_set(other)
        exact.append(1.0 if a == b else 0.0)
        union = a | b
        jaccards.append((len(a & b) / len(union)) if union else 1.0)
        chars.append(_best_char_similarity(a, b))
        status.append(1.0 if rec.annotation_status == other.annotation_status else 0.0)
        amb.append(1.0 if rec.ambiguity_class == other.ambiguity_class else 0.0)
        pa = set(rec.phenomena)
        pb = set(other.phenomena)
        pu = pa | pb
        phen.append((len(pa & pb) / len(pu)) if pu else 1.0)
        status_pairs.append((rec.annotation_status, other.annotation_status))
        amb_pairs.append((rec.ambiguity_class, other.ambiguity_class))
    if not exact:
        raise ValueError(NO_AGREEMENT_DATA)
    n = len(exact)
    return PairAgreement(
        n_pairs=n,
        exact_set_agreement=sum(exact) / n,
        mean_jaccard=sum(jaccards) / n,
        mean_char_similarity=sum(chars) / n,
        status_agreement=sum(status) / n,
        ambiguity_agreement=sum(amb) / n,
        phenomenon_jaccard=sum(phen) / n,
        kappa_status=_cohen_kappa(status_pairs),
        kappa_ambiguity=_cohen_kappa(amb_pairs),
        notes=(
            "Primary: exact reference-set agreement and Jaccard. "
            "Character similarity is 1-CER over the best reference pair. "
            "Cohen's kappa is secondary and omitted when the label space is degenerate."
        ),
        official_result=False,
    )


def references_disagree(primary: AnnotationRecord, secondary: AnnotationRecord) -> bool:
    return _ref_set(primary) != _ref_set(secondary)


def multi_reference_not_disagreement(record: AnnotationRecord) -> bool:
    """True when one annotator recorded several valid refs, not a pair conflict."""
    return record.ambiguity_class == "multi_reference" and len(_ref_set(record)) > 1
