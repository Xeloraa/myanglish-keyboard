"""Adjudication overlays. Never mutate the raw collection record."""

from __future__ import annotations

from typing import Any

from .annotation import AnnotationError, AnnotationRecord, annotation_from_dict
from .ids import ANNOTATOR_RE, RECORD_RE, IdError, require_match
from .pipeline import now_utc, transition

ACTIONS = frozenset({"select_a", "select_b", "new_reference", "unresolved", "reject"})


def _copy_refs(record: AnnotationRecord) -> list[dict[str, Any]]:
    out = []
    for item in record.references:
        if isinstance(item, dict):
            out.append(dict(item))
        else:
            out.append({"burmese": str(item), "is_primary": not out})
    return out


def apply_adjudication(
    *,
    raw_record_id: str,
    primary: AnnotationRecord,
    secondary: AnnotationRecord,
    action: str,
    adjudicator_id: str,
    references: list[dict[str, Any]] | None = None,
    notes: str = "",
    annotation_id: str = "",
) -> AnnotationRecord:
    """Build an overlay. The raw submission is not an argument and cannot be edited."""
    if action not in ACTIONS:
        raise AnnotationError(f"unknown adjudication action: {action}")
    if primary.raw_record_id != secondary.raw_record_id:
        raise AnnotationError("primary and secondary raw_record_id must match")
    if primary.raw_record_id != raw_record_id:
        raise AnnotationError("adjudication raw_record_id does not match overlays")
    try:
        require_match(adjudicator_id, ANNOTATOR_RE, "adjudicator_id")
        require_match(raw_record_id, RECORD_RE, "raw_record_id")
    except IdError as exc:
        raise AnnotationError(str(exc)) from exc

    if action == "select_a":
        refs = _copy_refs(primary)
        selected_from = "a"
        status = primary.annotation_status if primary.annotation_status != "rejected" else "confirmed"
        pipeline = transition("disagreement", "adjudicated", actor=adjudicator_id, reason=action)
        ambiguity = primary.ambiguity_class
        phenomena = list(primary.phenomena)
        is_oov = primary.is_oov
        is_code = primary.is_code_switched
    elif action == "select_b":
        refs = _copy_refs(secondary)
        selected_from = "b"
        status = secondary.annotation_status if secondary.annotation_status != "rejected" else "confirmed"
        pipeline = transition("disagreement", "adjudicated", actor=adjudicator_id, reason=action)
        ambiguity = secondary.ambiguity_class
        phenomena = list(secondary.phenomena)
        is_oov = secondary.is_oov
        is_code = secondary.is_code_switched
    elif action == "new_reference":
        if not references:
            raise AnnotationError("new_reference requires references")
        refs = list(references)
        selected_from = "new"
        status = "confirmed"
        pipeline = transition("disagreement", "adjudicated", actor=adjudicator_id, reason=action)
        ambiguity = "multi_reference" if len(refs) > 1 else "clear"
        phenomena = sorted(set(primary.phenomena) | set(secondary.phenomena))
        is_oov = primary.is_oov or secondary.is_oov
        is_code = primary.is_code_switched or secondary.is_code_switched
    elif action == "unresolved":
        refs = references or _copy_refs(primary)
        selected_from = ""
        status = "unresolved"
        pipeline = transition("disagreement", "unresolved", actor=adjudicator_id, reason=action)
        ambiguity = "unresolved"
        phenomena = []
        is_oov = False
        is_code = False
    else:
        refs = []
        selected_from = ""
        status = "rejected"
        pipeline = transition("disagreement", "rejected", actor=adjudicator_id, reason=action)
        ambiguity = "unresolved"
        phenomena = []
        is_oov = False
        is_code = False

    ann_id = annotation_id or ("r_adj" + raw_record_id[2:12])
    payload = {
        "annotation_schema_version": "1.0.0",
        "id": ann_id,
        "raw_record_id": raw_record_id,
        "annotator_id": adjudicator_id,
        "annotation_status": status,
        "references": refs,
        "round": "adjudication",
        "pipeline_status": pipeline,
        "ambiguity_class": ambiguity,
        "phenomena": phenomena,
        "is_oov": is_oov,
        "is_code_switched": is_code,
        "notes": notes,
        "notes_private": notes,
        "adjudicator_id": adjudicator_id,
        "adjudication_action": action,
        "selected_from": selected_from,
        "created_at": now_utc(),
        "target_references": [
            str(item.get("burmese", "")) if isinstance(item, dict) else str(item) for item in refs
        ],
    }
    return annotation_from_dict(payload)
