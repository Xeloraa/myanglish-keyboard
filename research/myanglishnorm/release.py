"""Fail-closed public release sanitization."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .collection_schema import CollectionRecord
from .ids import looks_identifying, new_release_id
from .pii import PiiError, find_pii_flags
from .schema import Example

RELEASE_DENIED = "RELEASE DENIED"
ALLOWED_PUBLIC_FIELDS = (
    "schema_version",
    "id",
    "myanglish",
    "references",
    "context",
    "task_type",
    "is_code_switched",
    "is_multiword",
    "is_ambiguous",
    "is_name",
    "script_class",
    "lemma_id",
    "origin",
    "source",
    "annotation_status",
)


class ReleaseError(ValueError):
    pass


@dataclass
class ReleaseDecision:
    allowed: bool
    reasons: list[str]
    public_row: dict[str, Any] | None


def _consent_ok(record: CollectionRecord | Example) -> list[str]:
    reasons = []
    if isinstance(record, CollectionRecord):
        if not record.consent.research_use:
            reasons.append("research_use is false")
        if not record.consent.public_release:
            reasons.append("public_release is false")
        if record.origin != "human":
            reasons.append("origin is not human")
        if record.environment != "production":
            reasons.append(f"environment is {record.environment}, not production")
        if record.pii_flags:
            reasons.append(f"pii_flags={record.pii_flags}")
        for field in (record.raw_myanglish, *record.intended_burmese, *record.target_burmese):
            flags = find_pii_flags(field)
            if flags:
                reasons.append(f"text PII {flags}")
        if looks_identifying(record.participant_id):
            reasons.append("participant_id looks identifying")
    else:
        if record.research_use_allowed is not True:
            reasons.append("research_use_allowed is not true")
        if record.public_release_allowed is not True:
            reasons.append("public_release_allowed is not true")
        if record.origin != "human":
            reasons.append("origin is not human")
        flags = find_pii_flags(record.myanglish)
        if flags:
            reasons.append(f"text PII {flags}")
        if record.participant_id and looks_identifying(record.participant_id):
            reasons.append("participant_id looks identifying")
    return reasons


def decide_collection_release(record: CollectionRecord) -> ReleaseDecision:
    reasons = _consent_ok(record)
    if reasons:
        return ReleaseDecision(False, reasons, None)
    public = {
        "schema_version": "1.0.0",
        "id": new_release_id(),
        "myanglish": record.raw_myanglish,
        "references": [{"burmese": item} for item in (record.intended_burmese or record.target_burmese)],
        "context": record.scenario or record.context,
        "task_type": record.task_type,
        "origin": "human",
        "source": "consented_collection",
        "annotation_status": record.annotation_status,
    }
    extra = set(public) - set(ALLOWED_PUBLIC_FIELDS)
    if extra:
        raise ReleaseError(f"internal error: extra public fields {extra}")
    return ReleaseDecision(True, [], public)


def decide_example_release(example: Example) -> ReleaseDecision:
    reasons = _consent_ok(example)
    if example.annotation_status in {"", "unannotated", "rejected", "unresolved"}:
        reasons.append(f"annotation_status={example.annotation_status or 'missing'}")
    if reasons:
        return ReleaseDecision(False, reasons, None)
    public = {
        "schema_version": example.schema_version,
        "id": new_release_id(),
        "myanglish": example.myanglish,
        "references": [
            {"burmese": ref.burmese, "is_primary": ref.is_primary}
            for ref in example.references
        ],
        "context": example.context,
        "task_type": example.task_type,
        "is_code_switched": example.is_code_switched,
        "is_multiword": example.is_multiword,
        "is_ambiguous": example.is_ambiguous,
        "is_name": example.is_name,
        "script_class": example.script_class,
        "lemma_id": example.lemma_id,
        "origin": "human",
        "source": "consented_collection",
        "annotation_status": example.annotation_status,
    }
    return ReleaseDecision(True, [], public)


def sanitize_examples(examples: list[Example]) -> list[dict[str, Any]]:
    released = []
    for example in examples:
        decision = decide_example_release(example)
        if decision.allowed and decision.public_row:
            released.append(decision.public_row)
    return released


def require_release_dir_clean(path_names: list[str]) -> None:
    lowered = [name.lower().replace("\\", "/") for name in path_names]
    if any(name == "raw" or "/raw/" in name or name.endswith("/raw") for name in lowered):
        raise ReleaseError(f"{RELEASE_DENIED}: raw path in release inputs")


def assert_not_raw_in_release(text: str) -> None:
    if '"participant_id"' in text or '"session_id"' in text:
        raise PiiError(f"{RELEASE_DENIED}: participant or session id leaked into release text")
