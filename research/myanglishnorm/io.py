"""JSONL / TSV IO. No third-party libraries."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Iterable, Iterator

from .schema import Example, example_from_dict

EXAMPLE_SUFFIXES = (".jsonl", ".jsonl.txt")


def iter_jsonl(path: Path) -> Iterator[dict]:
    with path.open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            text = line.strip()
            if not text or text.startswith("#"):
                continue
            try:
                obj = json.loads(text)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_no}: invalid JSON") from exc
            if not isinstance(obj, dict):
                raise ValueError(f"{path}:{line_no}: expected object")
            yield obj


def load_examples(path: Path) -> list[Example]:
    return [example_from_dict(raw) for raw in iter_jsonl(path)]


def write_jsonl(path: Path, rows: Iterable[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")))
            handle.write("\n")


def example_to_dict(example: Example) -> dict:
    return {
        "schema_version": example.schema_version,
        "id": example.id,
        "myanglish": example.myanglish,
        "references": [
            {
                "burmese": ref.burmese,
                "is_primary": ref.is_primary,
                "confidence": ref.confidence,
                "notes": ref.notes,
            }
            for ref in example.references
        ],
        "alternate_myanglish": example.alternate_myanglish,
        "context": example.context,
        "annotator_id": example.annotator_id,
        "speaker_id": example.speaker_id,
        "source": example.source,
        "origin": example.origin,
        "collection_id": example.collection_id,
        "is_code_switched": example.is_code_switched,
        "is_multiword": example.is_multiword,
        "is_oov": example.is_oov,
        "is_ambiguous": example.is_ambiguous,
        "is_name": example.is_name,
        "is_uncertain": example.is_uncertain,
        "script_class": example.script_class,
        "confidence": example.confidence,
        "notes": example.notes,
        "split_group": example.split_group,
        "lemma_id": example.lemma_id,
        "license": example.license,
        "created_at": example.created_at,
        "participant_id": example.participant_id,
        "session_id": example.session_id,
        "task_id": example.task_id,
        "task_type": example.task_type,
        "annotation_status": example.annotation_status,
        "research_use_allowed": example.research_use_allowed,
        "public_release_allowed": example.public_release_allowed,
        "publication_example_allowed": example.publication_example_allowed,
        "pipeline_status": example.pipeline_status,
        "phenomena": example.phenomena,
        "ambiguity_class": example.ambiguity_class,
    }


def write_examples(path: Path, examples: Iterable[Example]) -> None:
    write_jsonl(path, (example_to_dict(ex) for ex in examples))


def write_engine_tsv(path: Path, examples: Iterable[Example]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["id", "myanglish"])
        for example in examples:
            writer.writerow([example.id, example.myanglish])


def is_example_file(path: Path) -> bool:
    name = path.name.lower()
    if name in {"readme.md", ".gitkeep", "example.template.json"}:
        return False
    if path.suffix.lower() == ".jsonl":
        return True
    return False


def discover_jsonl(directory: Path) -> list[Path]:
    if not directory.is_dir():
        return []
    found = [p for p in sorted(directory.iterdir()) if p.is_file() and is_example_file(p)]
    return found
