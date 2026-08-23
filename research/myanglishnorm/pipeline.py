"""Explicit gold-pipeline states. Backwards transitions into a frozen gold row are forbidden."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

PIPELINE_STATUSES = frozenset(
    {
        "unannotated",
        "primary_annotated",
        "second_annotated",
        "disagreement",
        "adjudicated",
        "gold",
        "rejected",
        "unresolved",
    }
)

# Linguistic decision stays separate from pipeline state (Phase B compatibility).
DECISIONS = frozenset({"confirmed", "probable", "ambiguous", "unresolved", "rejected"})
AMBIGUITY_CLASSES = frozenset({"clear", "multi_reference", "ambiguous", "unresolved"})
SAMPLING_OUTCOMES = frozenset({"", "not_sampled", "sampled"})

ALLOWED_TRANSITIONS: dict[str, frozenset[str]] = {
    "unannotated": frozenset({"primary_annotated", "rejected"}),
    "primary_annotated": frozenset({"second_annotated", "gold", "rejected", "unresolved"}),
    "second_annotated": frozenset({"disagreement", "adjudicated", "gold", "rejected"}),
    "disagreement": frozenset({"adjudicated", "unresolved", "rejected"}),
    "adjudicated": frozenset({"gold", "unresolved", "rejected"}),
    "gold": frozenset(),
    "rejected": frozenset(),
    "unresolved": frozenset({"adjudicated", "rejected"}),
}


class PipelineError(ValueError):
    pass


def can_transition(current: str, nxt: str, *, sampling_outcome: str = "") -> bool:
    if current not in PIPELINE_STATUSES or nxt not in PIPELINE_STATUSES:
        return False
    if nxt not in ALLOWED_TRANSITIONS.get(current, frozenset()):
        return False
    if current == "primary_annotated" and nxt == "gold":
        return sampling_outcome == "not_sampled"
    if current == "primary_annotated" and nxt == "second_annotated":
        return sampling_outcome == "sampled"
    if current == "second_annotated" and nxt == "gold":
        # Agreement: second annotation matches primary; still not a skip of disagreement
        # if they differ. Callers must only request this when sets match.
        return True
    return True


def transition(
    current: str,
    nxt: str,
    *,
    sampling_outcome: str = "",
    actor: str,
    reason: str,
) -> str:
    if not can_transition(current, nxt, sampling_outcome=sampling_outcome):
        raise PipelineError(f"illegal transition {current} -> {nxt} (sampling={sampling_outcome})")
    if nxt == "gold" and current == "unannotated":
        raise PipelineError("cannot skip annotation to gold")
    _ = actor, reason
    return nxt


@dataclass
class AuditEvent:
    raw_record_id: str
    from_status: str
    to_status: str
    actor: str
    reason: str
    timestamp: str

    def to_dict(self) -> dict:
        return {
            "raw_record_id": self.raw_record_id,
            "from_status": self.from_status,
            "to_status": self.to_status,
            "actor": self.actor,
            "reason": self.reason,
            "timestamp": self.timestamp,
        }


class AuditLog:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("", encoding="utf-8")

    def append(self, event: AuditEvent) -> None:
        with self.path.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(event.to_dict(), ensure_ascii=False))
            handle.write("\n")


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def infer_pipeline_status(annotation_status: str, pipeline_status: str = "") -> str:
    if pipeline_status:
        if pipeline_status not in PIPELINE_STATUSES:
            raise PipelineError(f"invalid pipeline_status: {pipeline_status}")
        return pipeline_status
    mapping = {
        "": "unannotated",
        "unannotated": "unannotated",
        "confirmed": "primary_annotated",
        "probable": "primary_annotated",
        "ambiguous": "primary_annotated",
        "unresolved": "unresolved",
        "rejected": "rejected",
    }
    return mapping.get(annotation_status, "unannotated")
