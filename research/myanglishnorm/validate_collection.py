"""Loud validation for collection stores and pipeline directories."""

from __future__ import annotations

from pathlib import Path

from .collection_schema import CollectionError, collection_record_from_dict
from .io import iter_jsonl
from .pii import PiiError, find_pii_flags, find_priming
from .store import CollectionStore


class ValidationReport:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.n = 0

    @property
    def ok(self) -> bool:
        return not self.errors


def validate_store(path: Path) -> ValidationReport:
    report = ValidationReport()
    if not path.exists() or path.stat().st_size == 0:
        report.warnings.append("store is empty; no human data")
        return report
    seen: set[str] = set()
    pairs: set[tuple[str, str]] = set()
    for line_no, row in enumerate(iter_jsonl(path), start=1):
        report.n += 1
        try:
            rec = collection_record_from_dict(row)
        except (CollectionError, PiiError, ValueError) as exc:
            report.errors.append(f"{path}:{line_no}: {exc}")
            continue
        if rec.id in seen:
            report.errors.append(f"{path}:{line_no}: duplicate id {rec.id}")
        seen.add(rec.id)
        pair = (rec.participant_id, rec.task_id)
        if pair in pairs:
            report.warnings.append(
                f"{path}:{line_no}: duplicate participant/task {rec.participant_id}/{rec.task_id}"
            )
        pairs.add(pair)
        if rec.collection_schema_version != "1.0.0":
            report.errors.append(f"{path}:{line_no}: unsupported schema")
        if not rec.source:
            report.errors.append(f"{path}:{line_no}: missing source")
        priming = find_priming(rec.raw_myanglish)
        if priming and rec.task_type == "prompted_natural_typing":
            report.warnings.append(
                f"{path}:{line_no}: response matches a denylisted romanization {priming}"
            )
    return report


def validate_release_tree(release_dir: Path, raw_dir: Path) -> ValidationReport:
    report = ValidationReport()
    if not release_dir.exists():
        report.warnings.append("release directory missing")
        return report
    for path in release_dir.rglob("*"):
        if path.is_dir() and path.name == "raw":
            report.errors.append(f"raw directory inside release: {path}")
        if path.is_file() and path.suffix == ".jsonl":
            for row in iter_jsonl(path):
                report.n += 1
                if "participant_id" in row or "session_id" in row:
                    report.errors.append(f"{path}: identifier field in release row")
                if row.get("public_release_allowed") is False:
                    report.errors.append(f"{path}: public_release_allowed is false")
                if row.get("consent", {}).get("public_release") is False:
                    report.errors.append(f"{path}: consent.public_release is false")
                text = str(row.get("myanglish", ""))
                flags = find_pii_flags(text)
                if flags:
                    report.errors.append(f"{path}: PII flags {flags}")
    if raw_dir.exists():
        for path in raw_dir.glob("*.jsonl"):
            if (release_dir / path.name).exists():
                report.errors.append(f"raw filename reused in release: {path.name}")
    return report


def load_valid_records(path: Path) -> list:
    return CollectionStore(path).records()
