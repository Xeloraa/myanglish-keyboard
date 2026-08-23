"""Researcher-facing collection statistics. No identities, no accuracy."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

from .collection_schema import CollectionRecord


@dataclass
class CollectionStats:
    total_submissions: int
    unique_participants: int
    unique_sessions: int
    submissions_per_participant: dict[str, int]
    task_coverage: dict[str, int]
    category_distribution: dict[str, int]
    task_type_distribution: dict[str, int]
    average_response_length: float
    unanswered_placeholder: int
    consent_research_use: int
    consent_public_release: int
    consent_publication_examples: int
    annotation_status: dict[str, int]
    duplicate_response_rate: float
    ambiguous_rate: float
    environment: dict[str, int]
    pii_flagged: int


def summarize(records: list[CollectionRecord], task_ids: list[str] | None = None) -> CollectionStats:
    per_participant: Counter[str] = Counter()
    tasks: Counter[str] = Counter()
    categories: Counter[str] = Counter()
    types: Counter[str] = Counter()
    statuses: Counter[str] = Counter()
    envs: Counter[str] = Counter()
    lengths: list[int] = []
    seen_pairs: Counter[tuple[str, str]] = Counter()
    research = public = publication = pii = 0
    ambiguous = 0
    for rec in records:
        per_participant[rec.participant_id] += 1
        tasks[rec.task_id] += 1
        categories[rec.category] += 1
        types[rec.task_type] += 1
        statuses[rec.annotation_status] += 1
        envs[rec.environment] += 1
        lengths.append(len(rec.raw_myanglish))
        seen_pairs[(rec.participant_id, rec.task_id)] += 1
        if rec.consent.research_use:
            research += 1
        if rec.consent.public_release:
            public += 1
        if rec.consent.publication_examples:
            publication += 1
        if rec.pii_flags:
            pii += 1
        if rec.annotation_status == "ambiguous":
            ambiguous += 1
    n = len(records)
    dups = sum(1 for count in seen_pairs.values() if count > 1)
    unanswered = 0
    if task_ids:
        answered = set(tasks)
        unanswered = len([tid for tid in task_ids if tid not in answered])
    return CollectionStats(
        total_submissions=n,
        unique_participants=len(per_participant),
        unique_sessions=len({rec.session_id for rec in records}),
        submissions_per_participant=dict(sorted(per_participant.items())),
        task_coverage=dict(sorted(tasks.items())),
        category_distribution=dict(sorted(categories.items())),
        task_type_distribution=dict(sorted(types.items())),
        average_response_length=(sum(lengths) / n) if n else 0.0,
        unanswered_placeholder=unanswered,
        consent_research_use=research,
        consent_public_release=public,
        consent_publication_examples=publication,
        annotation_status=dict(sorted(statuses.items())),
        duplicate_response_rate=(dups / len(seen_pairs)) if seen_pairs else 0.0,
        ambiguous_rate=(ambiguous / n) if n else 0.0,
        environment=dict(sorted(envs.items())),
        pii_flagged=pii,
    )


def stats_to_public_dict(stats: CollectionStats) -> dict:
    """Drop raw participant tokens from researcher output."""
    counts = list(stats.submissions_per_participant.values())
    return {
        "total_submissions": stats.total_submissions,
        "unique_participants": stats.unique_participants,
        "unique_sessions": stats.unique_sessions,
        "submissions_per_participant_counts": {
            "min": min(counts) if counts else 0,
            "max": max(counts) if counts else 0,
            "mean": (sum(counts) / len(counts)) if counts else 0.0,
        },
        "task_coverage": stats.task_coverage,
        "category_distribution": stats.category_distribution,
        "task_type_distribution": stats.task_type_distribution,
        "average_response_length": stats.average_response_length,
        "unanswered_tasks": stats.unanswered_placeholder,
        "consent": {
            "research_use": stats.consent_research_use,
            "public_release": stats.consent_public_release,
            "publication_examples": stats.consent_publication_examples,
        },
        "annotation_status": stats.annotation_status,
        "duplicate_response_rate": stats.duplicate_response_rate,
        "ambiguous_rate": stats.ambiguous_rate,
        "environment": stats.environment,
        "pii_flagged": stats.pii_flagged,
        "notes": "No benchmark metrics. Identifiers are not shown.",
    }
