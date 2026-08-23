"""Append-only JSONL stores. Existing record ids are never overwritten."""

from __future__ import annotations

import json
import threading
from pathlib import Path
from typing import Any, Iterator

from .collection_schema import CollectionRecord, collection_record_from_dict
from .io import iter_jsonl, write_jsonl


class ImmutabilityError(ValueError):
    pass


class JsonlStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self._lock = threading.Lock()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("", encoding="utf-8")

    def __iter__(self) -> Iterator[dict[str, Any]]:
        yield from iter_jsonl(self.path)

    def ids(self) -> set[str]:
        found: set[str] = set()
        if not self.path.exists() or self.path.stat().st_size == 0:
            return found
        for row in self:
            rec_id = row.get("id")
            if rec_id:
                found.add(str(rec_id))
        return found

    def append(self, row: dict[str, Any]) -> None:
        rec_id = str(row.get("id", "")).strip()
        if not rec_id:
            raise ImmutabilityError("cannot append a row without id")
        with self._lock:
            if rec_id in self.ids():
                raise ImmutabilityError(f"refusing to overwrite existing id {rec_id}")
            with self.path.open("a", encoding="utf-8", newline="\n") as handle:
                handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")))
                handle.write("\n")

    def overwrite_forbidden(self, _text: str) -> None:
        raise ImmutabilityError("raw stores are append-only")


class CollectionStore(JsonlStore):
    def records(self) -> list[CollectionRecord]:
        if not self.path.exists() or self.path.stat().st_size == 0:
            return []
        return [collection_record_from_dict(row) for row in self]

    def append_record(self, record: CollectionRecord) -> None:
        self.append(record.to_dict())


def snapshot_copy(source: Path, dest: Path) -> int:
    """Copy JSONL rows to dest without mutating source. Refuses id collisions."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    existing: set[str] = set()
    rows: list[dict] = []
    if dest.exists() and dest.stat().st_size:
        for row in iter_jsonl(dest):
            existing.add(str(row.get("id", "")))
            rows.append(row)
    added = 0
    for row in iter_jsonl(source):
        rec_id = str(row.get("id", ""))
        if rec_id in existing:
            raise ImmutabilityError(f"id already present in destination: {rec_id}")
        rows.append(row)
        existing.add(rec_id)
        added += 1
    write_jsonl(dest, rows)
    return added
