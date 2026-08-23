"""Content-addressable dataset freeze. Never mutate a frozen version in place."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from . import NO_HUMAN_DATA
from .io import example_to_dict, write_jsonl
from .schema import Example

FREEZE_SCHEMA_VERSION = "1.0.0"


class FreezeError(ValueError):
    pass


def canonical_hash(examples: list[Example]) -> str:
    rows = [example_to_dict(ex) for ex in examples]
    rows.sort(key=lambda row: row.get("id", ""))
    blob = json.dumps(rows, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


@dataclass
class FreezeManifest:
    dataset_version: str
    created_at: str
    schema_version: str
    freeze_schema_version: str
    row_count: int
    content_sha256: str
    split_counts: dict
    category_counts: dict
    annotation_counts: dict
    agreement: str
    rejection_count: int
    consent_stats: dict
    pii_scan: str
    leakage: str
    notes: str

    def to_dict(self) -> dict:
        return self.__dict__.copy()


def freeze_dataset(
    examples: list[Example],
    dest_dir: Path,
    *,
    version: str,
    split_counts: dict | None = None,
    category_counts: dict | None = None,
    annotation_counts: dict | None = None,
    agreement: str = "[NOT YET AVAILABLE]",
    rejection_count: int = 0,
    consent_stats: dict | None = None,
    pii_scan: str = "[NOT YET AVAILABLE]",
    leakage: str = "[NOT YET AVAILABLE]",
    notes: str = "",
) -> FreezeManifest:
    if not examples:
        raise FreezeError(NO_HUMAN_DATA)
    if any(ex.origin != "human" for ex in examples):
        raise FreezeError("freeze requires origin=human rows only")
    if dest_dir.exists() and any(dest_dir.iterdir()):
        raise FreezeError(f"frozen dataset already exists: {dest_dir}")
    dest_dir.mkdir(parents=True, exist_ok=True)
    digest = canonical_hash(examples)
    write_jsonl(dest_dir / "examples.jsonl", (example_to_dict(ex) for ex in examples))
    manifest = FreezeManifest(
        dataset_version=version,
        created_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        schema_version="1.0.0",
        freeze_schema_version=FREEZE_SCHEMA_VERSION,
        row_count=len(examples),
        content_sha256=digest,
        split_counts=split_counts or {},
        category_counts=category_counts or {},
        annotation_counts=annotation_counts or {},
        agreement=agreement,
        rejection_count=rejection_count,
        consent_stats=consent_stats or {},
        pii_scan=pii_scan,
        leakage=leakage,
        notes=notes or "Frozen snapshot. Create a new version instead of editing this folder.",
    )
    (dest_dir / "manifest.json").write_text(
        json.dumps(manifest.to_dict(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (dest_dir / "SHA256").write_text(digest + "\n", encoding="utf-8")
    return manifest


def verify_freeze(dest_dir: Path, examples: list[Example]) -> bool:
    recorded = (dest_dir / "SHA256").read_text(encoding="utf-8").strip()
    return recorded == canonical_hash(examples)
