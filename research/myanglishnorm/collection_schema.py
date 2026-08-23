"""Raw collection records. Separate from Phase A benchmark examples."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from unicodedata import normalize as u_normalize

from .ids import (
    BATCH_RE,
    PARTICIPANT_RE,
    RECORD_RE,
    SESSION_RE,
    TASK_RE,
    IdError,
    looks_identifying,
    require_match,
)
from .pii import PiiError, find_pii_flags
from .schema import SchemaError, TASK_TYPES

COLLECTION_SCHEMA_VERSION = "1.0.0"
ENVIRONMENTS = frozenset({"development", "staging", "production"})
AGE_RANGES = frozenset(
    {
        "",
        "18-24",
        "25-34",
        "35-44",
        "45-54",
        "55-64",
        "65+",
        "prefer_not_to_say",
    }
)
REGIONS = frozenset(
    {
        "",
        "myanmar",
        "thailand",
        "singapore",
        "malaysia",
        "other_sea",
        "other_diaspora",
        "prefer_not_to_say",
    }
)
PROFICIENCY = frozenset({"", "native", "fluent", "heritage", "learner", "prefer_not_to_say"})
FREQUENCY = frozenset(
    {"", "daily", "weekly", "monthly", "rarely", "never", "prefer_not_to_say"}
)
PLATFORMS = frozenset(
    {"", "phone", "computer", "both", "prefer_not_to_say"}
)
CONFIDENCES = frozenset({"", "high", "medium", "low"})


class CollectionError(SchemaError):
    pass


@dataclass
class ConsentState:
    participation: bool
    research_use: bool
    public_release: bool
    publication_examples: bool
    age_attested: bool
    minimum_age_policy: int

    def validate(self) -> None:
        if not self.participation:
            raise CollectionError("participation consent is required to store a session")
        if self.public_release and not self.research_use:
            raise CollectionError("public_release cannot be true when research_use is false")
        if self.publication_examples and not self.research_use:
            raise CollectionError("publication_examples cannot be true when research_use is false")
        if self.publication_examples and not self.public_release:
            # Publication examples are a subset of public-release text.
            raise CollectionError(
                "publication_examples cannot be true when public_release is false"
            )
        if not self.age_attested:
            raise CollectionError("age attestation is required")
        if self.minimum_age_policy < 18:
            # Allowed as a config choice, but must be an explicit integer.
            if self.minimum_age_policy < 13:
                raise CollectionError("minimum_age_policy below 13 is not supported")


@dataclass
class OptionalMetadata:
    age_range: str = ""
    region_broad: str = ""
    primary_language: str = ""
    burmese_proficiency: str = ""
    uses_myanglish_regularly: bool | None = None
    myanglish_frequency: str = ""
    typing_platform: str = ""

    def validate(self) -> None:
        if self.age_range not in AGE_RANGES:
            raise CollectionError(f"invalid age_range: {self.age_range}")
        if self.region_broad not in REGIONS:
            raise CollectionError(f"invalid region_broad: {self.region_broad}")
        if self.burmese_proficiency not in PROFICIENCY:
            raise CollectionError(f"invalid burmese_proficiency: {self.burmese_proficiency}")
        if self.myanglish_frequency not in FREQUENCY:
            raise CollectionError(f"invalid myanglish_frequency: {self.myanglish_frequency}")
        if self.typing_platform not in PLATFORMS:
            raise CollectionError(f"invalid typing_platform: {self.typing_platform}")
        if self.primary_language and looks_identifying(self.primary_language):
            raise CollectionError("primary_language looks identifying")


@dataclass
class CollectionRecord:
    collection_schema_version: str
    id: str
    participant_id: str
    session_id: str
    task_id: str
    task_type: str
    raw_myanglish: str
    intended_burmese: list[str]
    origin: str
    source: str
    collection_batch: str
    environment: str
    consent: ConsentState
    annotation_status: str = "unannotated"
    target_burmese: list[str] = field(default_factory=list)
    scenario: str = ""
    context: str = ""
    category: str = ""
    self_confidence: str = ""
    would_type_differently: bool = False
    alternate_self_report: str = ""
    metadata: OptionalMetadata = field(default_factory=OptionalMetadata)
    created_at: str = ""
    notes: str = ""
    pii_flags: list[str] = field(default_factory=list)

    @property
    def raw_myanglish_nfc(self) -> str:
        return u_normalize("NFC", self.raw_myanglish)

    def to_dict(self) -> dict[str, Any]:
        return {
            "collection_schema_version": self.collection_schema_version,
            "id": self.id,
            "participant_id": self.participant_id,
            "session_id": self.session_id,
            "task_id": self.task_id,
            "task_type": self.task_type,
            "raw_myanglish": self.raw_myanglish,
            "raw_myanglish_nfc": self.raw_myanglish_nfc,
            "intended_burmese": self.intended_burmese,
            "target_burmese": self.target_burmese,
            "scenario": self.scenario,
            "context": self.context,
            "category": self.category,
            "origin": self.origin,
            "source": self.source,
            "collection_batch": self.collection_batch,
            "environment": self.environment,
            "annotation_status": self.annotation_status,
            "self_confidence": self.self_confidence,
            "would_type_differently": self.would_type_differently,
            "alternate_self_report": self.alternate_self_report,
            "consent": {
                "participation": self.consent.participation,
                "research_use": self.consent.research_use,
                "public_release": self.consent.public_release,
                "publication_examples": self.consent.publication_examples,
                "age_attested": self.consent.age_attested,
                "minimum_age_policy": self.consent.minimum_age_policy,
            },
            "metadata": {
                "age_range": self.metadata.age_range,
                "region_broad": self.metadata.region_broad,
                "primary_language": self.metadata.primary_language,
                "burmese_proficiency": self.metadata.burmese_proficiency,
                "uses_myanglish_regularly": self.metadata.uses_myanglish_regularly,
                "myanglish_frequency": self.metadata.myanglish_frequency,
                "typing_platform": self.metadata.typing_platform,
            },
            "created_at": self.created_at,
            "notes": self.notes,
            "pii_flags": self.pii_flags,
        }


def _str_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value] if value else []
    if not isinstance(value, list):
        raise CollectionError("expected a string list")
    return [str(item) for item in value if str(item).strip()]


def consent_from_dict(raw: dict[str, Any]) -> ConsentState:
    if not isinstance(raw, dict):
        raise CollectionError("consent must be an object")
    state = ConsentState(
        participation=bool(raw.get("participation")),
        research_use=bool(raw.get("research_use")),
        public_release=bool(raw.get("public_release")),
        publication_examples=bool(raw.get("publication_examples")),
        age_attested=bool(raw.get("age_attested")),
        minimum_age_policy=int(raw.get("minimum_age_policy", 18)),
    )
    state.validate()
    return state


def metadata_from_dict(raw: Any) -> OptionalMetadata:
    data = raw if isinstance(raw, dict) else {}

    def opt_bool(value: Any) -> bool | None:
        if value is None or value == "":
            return None
        if isinstance(value, bool):
            return value
        raise CollectionError("uses_myanglish_regularly must be boolean or null")

    meta = OptionalMetadata(
        age_range=str(data.get("age_range", "")),
        region_broad=str(data.get("region_broad", "")),
        primary_language=str(data.get("primary_language", "")),
        burmese_proficiency=str(data.get("burmese_proficiency", "")),
        uses_myanglish_regularly=opt_bool(data.get("uses_myanglish_regularly")),
        myanglish_frequency=str(data.get("myanglish_frequency", "")),
        typing_platform=str(data.get("typing_platform", "")),
    )
    meta.validate()
    return meta


def collection_record_from_dict(raw: dict[str, Any]) -> CollectionRecord:
    if not isinstance(raw, dict):
        raise CollectionError("collection record must be an object")
    version = raw.get("collection_schema_version", COLLECTION_SCHEMA_VERSION)
    if version != COLLECTION_SCHEMA_VERSION:
        raise CollectionError(f"unsupported collection_schema_version: {version}")
    origin = raw.get("origin", "human")
    if origin not in {"human", "test_only"}:
        raise CollectionError(
            f"collection origin must be human or test_only, not {origin!r}"
        )
    environment = raw.get("environment", "development")
    if environment not in ENVIRONMENTS:
        raise CollectionError(f"invalid environment: {environment}")
    task_type = raw.get("task_type", "")
    if task_type not in TASK_TYPES or not task_type:
        raise CollectionError(f"invalid task_type: {task_type}")
    raw_text = raw.get("raw_myanglish")
    if not isinstance(raw_text, str) or raw_text == "":
        raise CollectionError("raw_myanglish must be a non-empty string; do not trim away content")
    if raw_text.strip() == "":
        raise CollectionError("raw_myanglish cannot be only whitespace")
    # Preserve the exact submitted string; do not strip or case-fold it.
    try:
        rec_id = require_match(str(raw.get("id", "")), RECORD_RE, "id")
        participant_id = require_match(
            str(raw.get("participant_id", "")), PARTICIPANT_RE, "participant_id"
        )
        session_id = require_match(str(raw.get("session_id", "")), SESSION_RE, "session_id")
        task_id = require_match(str(raw.get("task_id", "")), TASK_RE, "task_id")
        batch = require_match(
            str(raw.get("collection_batch", "")), BATCH_RE, "collection_batch"
        )
    except IdError as exc:
        raise CollectionError(str(exc)) from exc
    if looks_identifying(participant_id):
        raise CollectionError("participant_id looks identifying")
    if raw.get("self_confidence", "") not in CONFIDENCES:
        raise CollectionError("invalid self_confidence")
    intended = _str_list(raw.get("intended_burmese"))
    target = _str_list(raw.get("target_burmese"))
    if task_type == "prompted_natural_typing" and not target:
        raise CollectionError("prompted tasks require target_burmese")
    if task_type == "free_natural_input" and not intended:
        raise CollectionError("free tasks require intended_burmese from the participant")
    pii_flags = list(raw.get("pii_flags") or find_pii_flags(raw_text))
    pii_flags.extend(find_pii_flags(" ".join(intended)))
    pii_flags = sorted(set(pii_flags))
    source = str(raw.get("source", "")).strip()
    if not source:
        raise CollectionError("missing source")
    record = CollectionRecord(
        collection_schema_version=str(version),
        id=rec_id,
        participant_id=participant_id,
        session_id=session_id,
        task_id=task_id,
        task_type=str(task_type),
        raw_myanglish=raw_text,
        intended_burmese=intended,
        origin=str(origin),
        source=source,
        collection_batch=batch,
        environment=str(environment),
        consent=consent_from_dict(raw.get("consent") or {}),
        annotation_status=str(raw.get("annotation_status", "unannotated")),
        target_burmese=target,
        scenario=str(raw.get("scenario", "")),
        context=str(raw.get("context", "")),
        category=str(raw.get("category", "")),
        self_confidence=str(raw.get("self_confidence", "")),
        would_type_differently=bool(raw.get("would_type_differently", False)),
        alternate_self_report=str(raw.get("alternate_self_report", "")),
        metadata=metadata_from_dict(raw.get("metadata")),
        created_at=str(raw.get("created_at", "")),
        notes=str(raw.get("notes", "")),
        pii_flags=pii_flags,
    )
    if record.annotation_status != "unannotated":
        raise CollectionError("raw collection records must remain unannotated")
    if origin == "human" and environment == "production" and pii_flags:
        raise PiiError(f"human production record {rec_id} has PII flags: {pii_flags}")
    return record
