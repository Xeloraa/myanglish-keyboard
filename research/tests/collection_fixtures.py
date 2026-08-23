"""Synthetic collection rows for tests. Not human data."""

from __future__ import annotations

from typing import Any

from myanglishnorm.collection_schema import collection_record_from_dict
from myanglishnorm.schema import example_from_dict


def raw_dict(**overrides: Any) -> dict[str, Any]:
    row: dict[str, Any] = {
        "collection_schema_version": "1.0.0",
        "id": "r_fixture000001",
        "participant_id": "p_fixture01aa",
        "session_id": "s_fixture01aa",
        "task_id": "t_greet_hello",
        "task_type": "prompted_natural_typing",
        "raw_myanglish": "hello chat form",
        "intended_burmese": [],
        "target_burmese": ["မင်္ဂလာပါ"],
        "category": "greetings",
        "origin": "test_only",
        "source": "collection_fixture",
        "collection_batch": "b_fixture",
        "environment": "development",
        "annotation_status": "unannotated",
        "consent": {
            "participation": True,
            "research_use": True,
            "public_release": False,
            "publication_examples": False,
            "age_attested": True,
            "minimum_age_policy": 18,
        },
        "metadata": {"age_range": "18-24", "region_broad": "myanmar"},
        "created_at": "2026-08-23T00:00:00Z",
    }
    row.update(overrides)
    if "consent" in overrides and isinstance(overrides["consent"], dict):
        merged = dict(row["consent"])
        merged.update(overrides["consent"])
        row["consent"] = merged
    return row


def record(**overrides: Any):
    return collection_record_from_dict(raw_dict(**overrides))


def example_row(**overrides: Any) -> dict[str, Any]:
    row = {
        "schema_version": "1.0.0",
        "id": "mn_fix_001",
        "myanglish": "hello chat form",
        "burmese": "မင်္ဂလာပါ",
        "origin": "human",
        "source": "collection_fixture",
        "annotator_id": "ann_01",
        "confidence": "high",
        "participant_id": "p_fixture01aa",
        "session_id": "s_fixture01aa",
        "annotation_status": "confirmed",
        "research_use_allowed": True,
        "public_release_allowed": True,
        "publication_example_allowed": False,
    }
    row.update(overrides)
    return row


def example(**overrides: Any):
    return example_from_dict(example_row(**overrides))
