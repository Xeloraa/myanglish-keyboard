"""Annotation overlays. Never mutate raw collection records."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .ids import ANNOTATOR_RE, RECORD_RE, IdError, require_match
from .phenomena import normalize_phenomena
from .pipeline import AMBIGUITY_CLASSES, infer_pipeline_status
from .schema import ANNOTATION_STATUSES, CONFIDENCES, SCRIPT_CLASSES, SchemaError

ANNOTATION_SCHEMA_VERSION = "1.0.0"
AGREEMENT_UNAVAILABLE = "NO AGREEMENT DATA AVAILABLE"
AGREEMENT_DATA_UNAVAILABLE = AGREEMENT_UNAVAILABLE


class AnnotationError(SchemaError):
    pass


@dataclass
class AnnotationRecord:
    annotation_schema_version: str
    id: str
    raw_record_id: str
    annotator_id: str
    annotation_status: str
    references: list[dict[str, Any]]
    is_ambiguous: bool = False
    is_code_switched: bool = False
    script_class: str = "natural_myanglish"
    confidence: str = "high"
    notes: str = ""
    round: str = "primary"
    pipeline_status: str = "primary_annotated"
    ambiguity_class: str = "clear"
    phenomena: list[str] = field(default_factory=list)
    phenomena_other: str = ""
    is_oov: bool = False
    created_at: str = ""
    target_references: list[str] = field(default_factory=list)
    normalized_references: list[str] = field(default_factory=list)
    notes_private: str = ""
    sampling_outcome: str = ""
    adjudicator_id: str = ""
    adjudication_action: str = ""
    selected_from: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "annotation_schema_version": self.annotation_schema_version,
            "id": self.id,
            "raw_record_id": self.raw_record_id,
            "annotator_id": self.annotator_id,
            "annotation_status": self.annotation_status,
            "references": self.references,
            "is_ambiguous": self.is_ambiguous,
            "is_code_switched": self.is_code_switched,
            "script_class": self.script_class,
            "confidence": self.confidence,
            "notes": self.notes,
            "round": self.round,
            "pipeline_status": self.pipeline_status,
            "ambiguity_class": self.ambiguity_class,
            "phenomena": self.phenomena,
            "phenomena_other": self.phenomena_other,
            "is_oov": self.is_oov,
            "created_at": self.created_at,
            "target_references": self.target_references,
            "normalized_references": self.normalized_references,
            "notes_private": self.notes_private,
            "sampling_outcome": self.sampling_outcome,
            "adjudicator_id": self.adjudicator_id,
            "adjudication_action": self.adjudication_action,
            "selected_from": self.selected_from,
        }


def annotation_from_dict(raw: dict[str, Any]) -> AnnotationRecord:
    if not isinstance(raw, dict):
        raise AnnotationError("annotation must be an object")
    version = raw.get("annotation_schema_version", ANNOTATION_SCHEMA_VERSION)
    if version != ANNOTATION_SCHEMA_VERSION:
        raise AnnotationError(f"unsupported annotation_schema_version: {version}")
    status = raw.get("annotation_status", "")
    if status not in ANNOTATION_STATUSES or status in {"", "unannotated"}:
        raise AnnotationError("annotation_status must be a decided status")
    refs = raw.get("references")
    if status != "rejected":
        if not isinstance(refs, list) or not refs:
            raise AnnotationError("non-rejected annotations need references")
    try:
        ann_id = require_match(str(raw.get("id", "")), RECORD_RE, "id")
        raw_id = require_match(str(raw.get("raw_record_id", "")), RECORD_RE, "raw_record_id")
        annotator = require_match(str(raw.get("annotator_id", "")), ANNOTATOR_RE, "annotator_id")
    except IdError as exc:
        raise AnnotationError(str(exc)) from exc
    script_class = raw.get("script_class", "natural_myanglish")
    if script_class not in SCRIPT_CLASSES:
        raise AnnotationError(f"invalid script_class: {script_class}")
    confidence = raw.get("confidence", "high")
    if confidence not in CONFIDENCES:
        raise AnnotationError(f"invalid confidence: {confidence}")
    ambiguity_class = str(raw.get("ambiguity_class") or ("ambiguous" if raw.get("is_ambiguous") else "clear"))
    if ambiguity_class not in AMBIGUITY_CLASSES:
        raise AnnotationError(f"invalid ambiguity_class: {ambiguity_class}")
    other_note = str(raw.get("phenomena_other", ""))
    phenomena = normalize_phenomena(list(raw.get("phenomena") or []), other_note)
    target_refs = [str(x) for x in raw.get("target_references") or []]
    norm_refs = [str(x) for x in raw.get("normalized_references") or []]
    if not target_refs:
        target_refs = [
            str(item.get("burmese", "")) if isinstance(item, dict) else str(item)
            for item in (refs or [])
        ]
        target_refs = [item for item in target_refs if item]
    return AnnotationRecord(
        annotation_schema_version=str(version),
        id=ann_id,
        raw_record_id=raw_id,
        annotator_id=annotator,
        annotation_status=str(status),
        references=list(refs or []),
        is_ambiguous=bool(raw.get("is_ambiguous", False)) or ambiguity_class in {"ambiguous", "multi_reference"},
        is_code_switched=bool(raw.get("is_code_switched", False)),
        script_class=str(script_class),
        confidence=str(confidence),
        notes=str(raw.get("notes", "")),
        round=str(raw.get("round", "primary")),
        pipeline_status=infer_pipeline_status(str(status), str(raw.get("pipeline_status", ""))),
        ambiguity_class=ambiguity_class,
        phenomena=phenomena,
        phenomena_other=other_note,
        is_oov=bool(raw.get("is_oov", False)),
        created_at=str(raw.get("created_at", "")),
        target_references=target_refs,
        normalized_references=norm_refs,
        notes_private=str(raw.get("notes_private", "")),
        sampling_outcome=str(raw.get("sampling_outcome", "")),
        adjudicator_id=str(raw.get("adjudicator_id", "")),
        adjudication_action=str(raw.get("adjudication_action", "")),
        selected_from=str(raw.get("selected_from", "")),
    )


def select_double_annotation_ids(record_ids: list[str], rate: float, seed: int) -> list[str]:
    from .sampling import SampledRow, SamplingConfig, select_double_annotation

    rows = [SampledRow(record_id=item) for item in record_ids]
    return select_double_annotation(rows, SamplingConfig(rate=rate, seed=seed))
