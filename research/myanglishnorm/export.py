"""Exports from raw collection to later pipeline stages."""

from __future__ import annotations

from .collection_schema import CollectionRecord
from .schema import Example, Reference
from .annotation import AnnotationRecord


def collection_to_unannotated_example(record: CollectionRecord) -> Example:
    refs = record.intended_burmese or record.target_burmese
    if not refs:
        refs = [""]
    return Example(
        schema_version="1.0.0",
        id=record.id,
        myanglish=record.raw_myanglish,
        references=[Reference(burmese=item, is_primary=i == 0) for i, item in enumerate(refs) if item],
        origin=record.origin,
        source=record.source,
        annotator_id="ann_pending",
        confidence="uncertain",
        context=record.scenario or record.context,
        speaker_id=record.participant_id,
        collection_id=record.collection_batch,
        participant_id=record.participant_id,
        session_id=record.session_id,
        task_id=record.task_id,
        task_type=record.task_type,
        annotation_status="unannotated",
        is_uncertain=True,
        lemma_id="",
        research_use_allowed=record.consent.research_use,
        public_release_allowed=record.consent.public_release,
        publication_example_allowed=record.consent.publication_examples,
        created_at=record.created_at,
        notes="Unannotated export. Not gold.",
    )


def apply_annotation(record: CollectionRecord, annotation: AnnotationRecord) -> Example:
    example = collection_to_unannotated_example(record)
    refs = []
    for i, item in enumerate(annotation.references):
        if isinstance(item, dict) and item.get("burmese"):
            refs.append(
                Reference(
                    burmese=str(item["burmese"]),
                    is_primary=bool(item.get("is_primary", i == 0)),
                    confidence=str(item.get("confidence", annotation.confidence)),
                    notes=str(item.get("notes", "")),
                )
            )
    if not refs and annotation.annotation_status != "rejected":
        refs = example.references
    example.references = refs
    example.annotator_id = annotation.annotator_id
    example.annotation_status = annotation.annotation_status
    example.is_ambiguous = annotation.is_ambiguous
    example.is_code_switched = annotation.is_code_switched
    example.script_class = annotation.script_class
    example.confidence = annotation.confidence
    example.is_uncertain = annotation.confidence in {"low", "uncertain"}
    example.notes = annotation.notes
    example.pipeline_status = annotation.pipeline_status
    example.phenomena = list(annotation.phenomena)
    example.ambiguity_class = annotation.ambiguity_class
    example.is_oov = annotation.is_oov
    return example
