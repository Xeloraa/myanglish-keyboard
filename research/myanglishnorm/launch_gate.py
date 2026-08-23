"""Fail-closed production collection launch. Do not assume ethics approval."""

from __future__ import annotations

from typing import Any

PLACEHOLDER_MARKERS = ("[", "RESEARCHER", "RESEARCH EMAIL", "INSTITUTION")
REVIEW_OK = frozenset({"approved", "not_required_documented"})


class LaunchBlocked(ValueError):
    pass


def _looks_placeholder(value: Any) -> bool:
    text = str(value or "").strip()
    if not text:
        return True
    if text.startswith("[") and text.endswith("]"):
        return True
    return any(marker in text for marker in ("[RESEARCHER", "[RESEARCH EMAIL", "[INSTITUTION"))


def production_launch_problems(config: dict[str, Any]) -> list[str]:
    problems = []
    if not bool(config.get("ethics_launch_approved")):
        problems.append("ethics_launch_approved is not true")
    review = str(config.get("institutional_review_status") or "not_determined")
    if review not in REVIEW_OK:
        problems.append(
            f"institutional_review_status={review!r} (need approved or not_required_documented)"
        )
    legal = str(config.get("legal_review_status") or "not_determined")
    if legal not in REVIEW_OK:
        problems.append(f"legal_review_status={legal!r} (need approved or not_required_documented)")
    if _looks_placeholder(config.get("researcher_name")):
        problems.append("researcher_name is missing or a placeholder")
    if _looks_placeholder(config.get("researcher_email")):
        problems.append("researcher_email is missing or a placeholder")
    if _looks_placeholder(config.get("institution")):
        problems.append("institution is missing or a placeholder")
    age = config.get("minimum_participant_age")
    if not isinstance(age, int) or age < 13:
        problems.append("minimum_participant_age must be an explicit integer >= 13")
    return problems


def assert_production_launch(config: dict[str, Any]) -> None:
    if str(config.get("mode", "development")) != "production":
        return
    problems = production_launch_problems(config)
    if problems:
        raise LaunchBlocked(
            "PRODUCTION COLLECTION REFUSED. Human decisions are incomplete: "
            + "; ".join(problems)
        )
