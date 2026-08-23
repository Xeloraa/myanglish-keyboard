"""Quality control: FLAG → REVIEW → DECISION. Never silently drop rows."""

from __future__ import annotations

from dataclasses import dataclass, field

from .collection_schema import CollectionRecord
from .ids import looks_identifying
from .pii import scan_text
from .pipeline import PIPELINE_STATUSES
from .schema import Example, ORIGINS
from .unicode_qc import is_valid_utf8_text, zawgyi_hint

FIXTURE_MARKERS = frozenset({"test_only", "unit_fixture", "collection_fixture", "project_authored_fixture"})


@dataclass
class QcIssue:
    record_id: str
    severity: str
    code: str
    message: str


@dataclass
class QcReport:
    issues: list[QcIssue] = field(default_factory=list)
    n: int = 0

    def add(self, record_id: str, severity: str, code: str, message: str) -> None:
        self.issues.append(QcIssue(record_id, severity, code, message))

    @property
    def fail_count(self) -> int:
        return sum(1 for item in self.issues if item.severity == "FAIL")

    @property
    def flag_count(self) -> int:
        return sum(1 for item in self.issues if item.severity == "FLAG")

    def to_dict(self) -> dict:
        return {
            "n": self.n,
            "fail_count": self.fail_count,
            "flag_count": self.flag_count,
            "issues": [item.__dict__ for item in self.issues],
            "notes": "Rows are flagged, not deleted.",
        }


def qc_collection(records: list[CollectionRecord]) -> QcReport:
    report = QcReport(n=len(records))
    seen_ids: set[str] = set()
    seen_pairs: set[tuple[str, str]] = set()
    texts: dict[str, list[str]] = {}
    for rec in records:
        rid = rec.id
        if rid in seen_ids:
            report.add(rid, "FAIL", "duplicate_id", "duplicate collection id")
        seen_ids.add(rid)
        pair = (rec.participant_id, rec.task_id)
        if pair in seen_pairs:
            report.add(rid, "FLAG", "duplicate_participant_task", "repeat submission for same task")
        seen_pairs.add(pair)
        if rec.origin not in ORIGINS:
            report.add(rid, "FAIL", "origin", f"invalid origin {rec.origin}")
        if rec.origin != "human":
            report.add(rid, "FAIL", "non_human", "non-human origin cannot enter gold")
        if rec.environment != "production":
            report.add(rid, "FAIL", "environment", f"environment is {rec.environment}")
        if rec.source in FIXTURE_MARKERS or rec.origin == "test_only":
            report.add(rid, "FAIL", "fixture", "looks like a test fixture")
        if not rec.consent.research_use:
            report.add(rid, "FAIL", "consent", "research_use is false")
        if not rec.raw_myanglish.strip():
            report.add(rid, "FAIL", "empty_myanglish", "empty Myanglish")
        if not is_valid_utf8_text(rec.raw_myanglish):
            report.add(rid, "FAIL", "unicode", "invalid Unicode in raw_myanglish")
        if zawgyi_hint(rec.raw_myanglish) or any(zawgyi_hint(item) for item in rec.intended_burmese):
            report.add(rid, "FLAG", "zawgyi", "possible Zawgyi bytes; review before gold")
        if looks_identifying(rec.participant_id):
            report.add(rid, "FAIL", "participant_id", "participant_id looks identifying")
        finding = scan_text(rec.raw_myanglish, field="raw_myanglish")
        if finding.verdict == "FAIL":
            report.add(rid, "FAIL", "pii", finding.explanation)
        elif finding.verdict == "FLAG":
            report.add(rid, "FLAG", "pii", finding.explanation)
        key = rec.raw_myanglish.strip().lower()
        texts.setdefault(key, []).append(rid)
    for key, ids in texts.items():
        if len(ids) > 1:
            for rid in ids[1:]:
                report.add(rid, "FLAG", "duplicate_text", f"same Myanglish as {ids[0]}")
    return report


def qc_examples(examples: list[Example], *, require_gold: bool = False) -> QcReport:
    report = QcReport(n=len(examples))
    seen: set[str] = set()
    for ex in examples:
        if ex.id in seen:
            report.add(ex.id, "FAIL", "duplicate_id", "duplicate example id")
        seen.add(ex.id)
        if not ex.myanglish.strip():
            report.add(ex.id, "FAIL", "empty_myanglish", "empty Myanglish")
        if not ex.references:
            report.add(ex.id, "FAIL", "empty_reference", "empty Burmese reference")
        if ex.origin != "human":
            report.add(ex.id, "FAIL", "non_human", "non-human origin")
        if ex.origin == "test_only" or ex.source in FIXTURE_MARKERS:
            report.add(ex.id, "FAIL", "fixture", "test fixture contamination")
        if require_gold and ex.annotation_status in {"", "unannotated", "rejected"}:
            report.add(ex.id, "FAIL", "not_gold", f"annotation_status={ex.annotation_status}")
        if require_gold and getattr(ex, "pipeline_status", "") not in {"", "gold"}:
            if getattr(ex, "pipeline_status", "") and ex.pipeline_status != "gold":
                report.add(ex.id, "FAIL", "pipeline", f"pipeline_status={ex.pipeline_status}")
        if ex.research_use_allowed is False:
            report.add(ex.id, "FAIL", "consent", "research_use_allowed is false")
        finding = scan_text(ex.myanglish, field="myanglish")
        if finding.verdict == "FAIL":
            report.add(ex.id, "FAIL", "pii", finding.explanation)
        elif finding.verdict == "FLAG":
            report.add(ex.id, "FLAG", "pii", finding.explanation)
        if ex.annotation_status not in {"", "unannotated", "confirmed", "probable", "ambiguous", "unresolved", "rejected"}:
            report.add(ex.id, "FAIL", "status", f"unknown annotation_status {ex.annotation_status}")
        if getattr(ex, "pipeline_status", "") and ex.pipeline_status not in PIPELINE_STATUSES | {""}:
            report.add(ex.id, "FAIL", "pipeline", "invalid pipeline_status")
        if zawgyi_hint(ex.myanglish) or any(zawgyi_hint(ref.burmese) for ref in ex.references):
            report.add(ex.id, "FLAG", "zawgyi", "possible Zawgyi")
    return report
