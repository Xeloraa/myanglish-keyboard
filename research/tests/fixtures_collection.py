"""Synthetic collection fixtures. Not human data."""

from __future__ import annotations

from typing import Any


def consent_ok(**overrides: Any) -> dict[str, Any]:
    data = {
        "participation": True,
        "research_use": True,
        "public_release": False,
        "publication_examples": False,
        "age_attested": True,
        "minimum_age_policy": 18,
    }
    data.update(overrides)
    return data


def record_dict(**overrides: Any) -> dict[str, Any]:
    data = {
        "collection_schema_version": "1.0.0",
        "id": "r_fixture000001",
        "participant_id": "p_fixture01aa",
        "session_id": "s_fixture01aa",
        "task_id": "t_greet_hello",
        "task_type": "prompted_natural_typing",
        "raw_myanglish": "hello there friend",
        "intended_burmese": [],
        "target_burmese": ["မင်္ဂလာပါ"],
        "category": "greetings",
        "origin": "test_only",
        "source": "unit_fixture",
        "collection_batch": "b_fixture",
        "environment": "development",
        "annotation_status": "unannotated",
        "consent": consent_ok(),
        "metadata": {},
        "created_at": "2026-08-23T00:00:00Z",
    }
    data.update(overrides)
    if "consent" in overrides:
        merged = consent_ok()
        merged.update(overrides["consent"])
        data["consent"] = merged
    return data
