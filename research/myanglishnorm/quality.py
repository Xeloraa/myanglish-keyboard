"""Dataset quality counts. Never invent statistics from fixtures."""

from __future__ import annotations

from collections import Counter
from typing import Iterable

from . import NO_HUMAN_DATA
from .collection_schema import CollectionRecord
from .pii import scan_text
from .schema import Example
from .unicode_qc import nfc, zawgyi_hint


def _norm_mya(text: str) -> str:
    return " ".join(nfc(text).casefold().split())


def quality_from_examples(examples: list[Example]) -> dict:
    human = [ex for ex in examples if ex.origin == "human"]
    if not human:
        return {"status": NO_HUMAN_DATA}
    parts = {ex.participant_id for ex in human if ex.participant_id}
    sessions = {ex.session_id for ex in human if ex.session_id}
    sources = {ex.source for ex in human if ex.source}
    targets = {ex.lemma_key for ex in human}
    spellings = {ex.spelling_key for ex in human}
    ref_counts = Counter(len(ex.references) for ex in human)
    n = len(human)
    amb = sum(1 for ex in human if ex.is_ambiguous or ex.ambiguity_class in {"ambiguous", "multi_reference"})
    oov = sum(1 for ex in human if ex.is_oov)
    code = sum(1 for ex in human if ex.is_code_switched)
    short = sum(1 for ex in human if len(ex.myanglish.replace(" ", "")) <= 4)
    multi = sum(1 for ex in human if ex.is_multiword or len(ex.myanglish.split()) >= 2)
    phen = Counter(label for ex in human for label in ex.phenomena)
    part_dist = Counter(ex.participant_id or "unknown" for ex in human)
    src_dist = Counter(ex.source or "unknown" for ex in human)
    missing = Counter()
    for ex in human:
        if not ex.participant_id:
            missing["participant_id"] += 1
        if not ex.session_id:
            missing["session_id"] += 1
        if not ex.lemma_id:
            missing["lemma_id"] += 1
        if not ex.created_at:
            missing["created_at"] += 1
    unicode_flags = sum(1 for ex in human if zawgyi_hint(ex.myanglish) or any(zawgyi_hint(r.burmese) for r in ex.references))
    pii = Counter()
    for ex in human:
        pii[scan_text(ex.myanglish).verdict] += 1
    exact = Counter(ex.myanglish for ex in human)
    normed = Counter(_norm_mya(ex.myanglish) for ex in human)
    refs = Counter(ref for ex in human for ref in ex.gold_strings)
    return {
        "status": "ok",
        "total_rows": n,
        "unique_participants": len(parts),
        "unique_sessions": len(sessions),
        "unique_sources": len(sources),
        "unique_target_words": len(targets),
        "unique_myanglish_spellings": len(spellings),
        "reference_count_distribution": dict(ref_counts),
        "ambiguity_rate": amb / n,
        "oov_rate": oov / n,
        "code_switch_rate": code / n,
        "short_token_rate": short / n,
        "multi_syllable_rate": multi / n,
        "phenomenon_distribution": dict(phen),
        "participant_contribution": dict(part_dist),
        "source_contribution": dict(src_dist),
        "missing_field_counts": dict(missing),
        "unicode_issue_count": unicode_flags,
        "pii_verdicts": dict(pii),
        "exact_duplicate_groups": sum(1 for c in exact.values() if c > 1),
        "normalized_duplicate_groups": sum(1 for c in normed.values() if c > 1),
        "target_reference_collisions": sum(1 for c in refs.values() if c > 1),
        "notes": "Human origin only. Fixtures excluded.",
    }


def quality_from_records(records: Iterable[CollectionRecord]) -> dict:
    human = [rec for rec in records if rec.origin == "human" and rec.environment == "production"]
    if not human:
        return {"status": NO_HUMAN_DATA}
    examples_like = []
    # Quality on raw rows uses collection fields directly.
    parts = {rec.participant_id for rec in human}
    sessions = {rec.session_id for rec in human}
    sources = {rec.source for rec in human}
    spellings = {_norm_mya(rec.raw_myanglish) for rec in human}
    n = len(human)
    pii = Counter()
    for rec in human:
        pii[scan_text(rec.raw_myanglish).verdict] += 1
    exact = Counter(rec.raw_myanglish for rec in human)
    _ = examples_like
    return {
        "status": "ok",
        "total_rows": n,
        "unique_participants": len(parts),
        "unique_sessions": len(sessions),
        "unique_sources": len(sources),
        "unique_target_words": len({item for rec in human for item in (rec.intended_burmese or rec.target_burmese)}),
        "unique_myanglish_spellings": len(spellings),
        "reference_count_distribution": dict(
            Counter(len(rec.intended_burmese or rec.target_burmese) for rec in human)
        ),
        "ambiguity_rate": None,
        "oov_rate": None,
        "code_switch_rate": None,
        "short_token_rate": sum(1 for rec in human if len(rec.raw_myanglish.replace(" ", "")) <= 4) / n,
        "multi_syllable_rate": sum(1 for rec in human if len(rec.raw_myanglish.split()) >= 2) / n,
        "phenomenon_distribution": {},
        "participant_contribution": dict(Counter(rec.participant_id for rec in human)),
        "source_contribution": dict(Counter(rec.source for rec in human)),
        "missing_field_counts": {},
        "unicode_issue_count": sum(1 for rec in human if zawgyi_hint(rec.raw_myanglish)),
        "pii_verdicts": dict(pii),
        "exact_duplicate_groups": sum(1 for c in exact.values() if c > 1),
        "normalized_duplicate_groups": sum(1 for c in Counter(_norm_mya(r.raw_myanglish) for r in human).values() if c > 1),
        "target_reference_collisions": None,
        "notes": "Raw collection quality. Annotation rates are unavailable until overlays exist.",
    }
