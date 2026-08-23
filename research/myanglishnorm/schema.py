"""Example record validation for schema 1.0.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from unicodedata import normalize as u_normalize

SCHEMA_VERSION = "1.0.0"
ORIGINS = frozenset({"human", "synthetic", "external", "generated", "test_only"})
SCRIPT_CLASSES = frozenset(
    {
        "natural_myanglish",
        "formal_romanization",
        "pure_english",
        "burmese_unicode",
        "mixed",
    }
)
CONFIDENCES = frozenset({"high", "medium", "low", "uncertain"})
ANNOTATION_STATUSES = frozenset(
    {
        "",
        "unannotated",
        "confirmed",
        "probable",
        "ambiguous",
        "unresolved",
        "rejected",
    }
)
TASK_TYPES = frozenset(
    {
        "",
        "prompted_natural_typing",
        "free_natural_input",
    }
)
REQUIRED = (
    "schema_version",
    "id",
    "myanglish",
    "origin",
    "source",
    "annotator_id",
    "confidence",
)


class SchemaError(ValueError):
    pass


@dataclass(frozen=True)
class Reference:
    burmese: str
    is_primary: bool = False
    confidence: str = "high"
    notes: str = ""

    def nfc(self) -> str:
        return u_normalize("NFC", self.burmese)


@dataclass
class Example:
    schema_version: str
    id: str
    myanglish: str
    references: list[Reference]
    origin: str
    source: str
    annotator_id: str
    confidence: str
    alternate_myanglish: list[str] = field(default_factory=list)
    context: str = ""
    speaker_id: str = ""
    collection_id: str = ""
    is_code_switched: bool = False
    is_multiword: bool = False
    is_oov: bool | None = None
    is_ambiguous: bool = False
    is_name: bool = False
    is_uncertain: bool = False
    script_class: str = "natural_myanglish"
    notes: str = ""
    split_group: str = ""
    lemma_id: str = ""
    license: str = ""
    created_at: str = ""
    participant_id: str = ""
    session_id: str = ""
    task_id: str = ""
    task_type: str = ""
    annotation_status: str = ""
    research_use_allowed: bool | None = None
    public_release_allowed: bool | None = None
    publication_example_allowed: bool | None = None
    pipeline_status: str = ""
    phenomena: list[str] = field(default_factory=list)
    ambiguity_class: str = ""

    @property
    def gold_strings(self) -> list[str]:
        return [ref.nfc() for ref in self.references]

    @property
    def primary_burmese(self) -> str:
        for ref in self.references:
            if ref.is_primary:
                return ref.nfc()
        return self.references[0].nfc() if self.references else ""

    @property
    def lemma_key(self) -> str:
        return self.lemma_id or self.primary_burmese

    @property
    def source_id(self) -> str:
        """Collection source key. Alias of `source`."""
        return self.source

    @property
    def spelling_key(self) -> str:
        return u_normalize("NFC", self.myanglish.strip().lower())

    @property
    def myanglish_nfc(self) -> str:
        return u_normalize("NFC", self.myanglish)


def _as_bool(value: Any, default: bool = False) -> bool:
    if value is None:
        return default
    if isinstance(value, bool):
        return value
    raise SchemaError(f"expected boolean, got {type(value).__name__}")


def _as_str(value: Any, default: str = "") -> str:
    if value is None:
        return default
    if isinstance(value, str):
        return value
    raise SchemaError(f"expected string, got {type(value).__name__}")


def _as_optional_bool(value: Any) -> bool | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    raise SchemaError(f"expected boolean or null, got {type(value).__name__}")


def parse_references(raw: dict[str, Any]) -> list[Reference]:
    refs_in = raw.get("references")
    if refs_in is None:
        single = raw.get("burmese")
        if isinstance(single, str) and single.strip():
            refs_in = [{"burmese": single, "is_primary": True}]
        elif isinstance(single, list):
            refs_in = [{"burmese": item, "is_primary": i == 0} for i, item in enumerate(single)]
        else:
            raise SchemaError("missing references (or burmese alias)")
    if not isinstance(refs_in, list) or not refs_in:
        raise SchemaError("references must be a non-empty list")

    parsed: list[Reference] = []
    for item in refs_in:
        if isinstance(item, str):
            parsed.append(Reference(burmese=item, is_primary=len(parsed) == 0))
            continue
        if not isinstance(item, dict) or not item.get("burmese"):
            raise SchemaError("each reference needs burmese")
        conf = item.get("confidence", "high")
        if conf not in CONFIDENCES:
            raise SchemaError(f"invalid reference confidence: {conf}")
        parsed.append(
            Reference(
                burmese=str(item["burmese"]),
                is_primary=bool(item.get("is_primary", False)),
                confidence=str(conf),
                notes=str(item.get("notes", "")),
            )
        )
    return parsed


def example_from_dict(raw: dict[str, Any]) -> Example:
    if not isinstance(raw, dict):
        raise SchemaError("example must be a JSON object")
    for key in REQUIRED:
        if key == "schema_version":
            continue
        if key not in raw or raw[key] in (None, ""):
            if key == "myanglish" or key not in raw:
                raise SchemaError(f"missing required field: {key}")

    version = raw.get("schema_version", SCHEMA_VERSION)
    if version != SCHEMA_VERSION:
        raise SchemaError(f"unsupported schema_version: {version}")

    origin = raw.get("origin")
    if origin not in ORIGINS:
        raise SchemaError(f"invalid origin: {origin}")
    confidence = raw.get("confidence")
    if confidence not in CONFIDENCES:
        raise SchemaError(f"invalid confidence: {confidence}")
    script_class = raw.get("script_class", "natural_myanglish")
    if script_class not in SCRIPT_CLASSES:
        raise SchemaError(f"invalid script_class: {script_class}")

    myanglish = _as_str(raw.get("myanglish")).strip()
    if not myanglish:
        raise SchemaError("myanglish must be non-empty")

    is_oov_raw = raw.get("is_oov", None)
    if is_oov_raw not in (None, True, False):
        raise SchemaError("is_oov must be boolean or null")

    consent = raw.get("consent") if isinstance(raw.get("consent"), dict) else {}
    research_use = raw.get("research_use_allowed", consent.get("research_use"))
    public_release = raw.get("public_release_allowed", consent.get("public_release"))
    publication = raw.get(
        "publication_example_allowed",
        consent.get("publication_examples"),
    )

    example = Example(
        schema_version=str(version),
        id=_as_str(raw.get("id")).strip(),
        myanglish=myanglish,
        references=parse_references(raw),
        origin=str(origin),
        source=_as_str(raw.get("source")).strip(),
        annotator_id=_as_str(raw.get("annotator_id")).strip(),
        confidence=str(confidence),
        alternate_myanglish=[str(x) for x in raw.get("alternate_myanglish") or []],
        context=_as_str(raw.get("context")),
        speaker_id=_as_str(raw.get("speaker_id")),
        collection_id=_as_str(raw.get("collection_id")),
        is_code_switched=_as_bool(raw.get("is_code_switched")),
        is_multiword=_as_bool(raw.get("is_multiword")),
        is_oov=is_oov_raw,
        is_ambiguous=_as_bool(raw.get("is_ambiguous")),
        is_name=_as_bool(raw.get("is_name")),
        is_uncertain=_as_bool(raw.get("is_uncertain")),
        script_class=str(script_class),
        notes=_as_str(raw.get("notes")),
        split_group=_as_str(raw.get("split_group")),
        lemma_id=_as_str(raw.get("lemma_id")),
        license=_as_str(raw.get("license")),
        created_at=_as_str(raw.get("created_at")),
        participant_id=_as_str(raw.get("participant_id")),
        session_id=_as_str(raw.get("session_id")),
        task_id=_as_str(raw.get("task_id")),
        task_type=_as_str(raw.get("task_type")),
        annotation_status=_as_str(raw.get("annotation_status")),
        research_use_allowed=_as_optional_bool(research_use),
        public_release_allowed=_as_optional_bool(public_release),
        publication_example_allowed=_as_optional_bool(publication),
        pipeline_status=_as_str(raw.get("pipeline_status")),
        phenomena=[str(x) for x in raw.get("phenomena") or []],
        ambiguity_class=_as_str(raw.get("ambiguity_class")),
    )
    if not example.id:
        raise SchemaError("id must be non-empty")
    if not example.source:
        raise SchemaError("source must be non-empty")
    if not example.annotator_id:
        raise SchemaError("annotator_id must be non-empty")
    if example.annotation_status not in ANNOTATION_STATUSES:
        raise SchemaError(f"invalid annotation_status: {example.annotation_status}")
    if example.task_type not in TASK_TYPES:
        raise SchemaError(f"invalid task_type: {example.task_type}")
    if example.pipeline_status and example.pipeline_status not in {
        "unannotated",
        "primary_annotated",
        "second_annotated",
        "disagreement",
        "adjudicated",
        "gold",
        "rejected",
        "unresolved",
    }:
        raise SchemaError(f"invalid pipeline_status: {example.pipeline_status}")
    return example
