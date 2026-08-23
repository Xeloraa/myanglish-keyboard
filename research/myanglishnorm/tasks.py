"""Task bank loading. Never expose researcher notes or romanization."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .ids import TASK_RE, require_match
from .pii import assert_no_priming
from .schema import TASK_TYPES, SchemaError

TASK_SCHEMA_VERSION = "1.0.0"
CATEGORIES = frozenset(
    {
        "greetings",
        "questions",
        "everyday_conversation",
        "family",
        "food",
        "school",
        "work",
        "travel",
        "shopping",
        "technology",
        "emotions",
        "time",
        "directions",
        "requests",
        "agreement_disagreement",
        "apologies",
        "thanks",
        "social_conversation",
        "names",
        "code_switching",
        "multiword_phrases",
        "difficult_ambiguous",
    }
)
LENGTHS = frozenset({"short_word", "long_word", "phrase", "sentence", "multiword"})
DIFFICULTIES = frozenset({"easy", "medium", "hard"})
PUBLIC_TASK_FIELDS = (
    "task_id",
    "task_type",
    "category",
    "difficulty",
    "target_length",
    "code_switching_expected",
    "ambiguity_expected",
    "chat_appropriate",
    "instruction_en",
    "instruction_my",
    "target_burmese",
    "scenario_en",
    "scenario_my",
)


class TaskError(SchemaError):
    pass


@dataclass(frozen=True)
class Task:
    task_id: str
    task_type: str
    category: str
    difficulty: str
    target_length: str
    code_switching_expected: bool
    ambiguity_expected: bool
    chat_appropriate: bool
    instruction_en: str
    instruction_my: str
    target_burmese: list[str]
    scenario_en: str
    scenario_my: str

    def public_dict(self) -> dict[str, Any]:
        payload = {
            "task_id": self.task_id,
            "task_type": self.task_type,
            "category": self.category,
            "difficulty": self.difficulty,
            "target_length": self.target_length,
            "code_switching_expected": self.code_switching_expected,
            "ambiguity_expected": self.ambiguity_expected,
            "chat_appropriate": self.chat_appropriate,
            "instruction_en": self.instruction_en,
            "instruction_my": self.instruction_my,
            "target_burmese": self.target_burmese if self.task_type == "prompted_natural_typing" else [],
            "scenario_en": self.scenario_en if self.task_type == "free_natural_input" else "",
            "scenario_my": self.scenario_my if self.task_type == "free_natural_input" else "",
        }
        assert_no_priming(_flatten(payload), where=self.task_id)
        return payload


def _flatten(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        out: list[str] = []
        for item in value:
            out.extend(_flatten(item))
        return out
    if isinstance(value, dict):
        out = []
        for item in value.values():
            out.extend(_flatten(item))
        return out
    return []


def task_from_dict(raw: dict[str, Any]) -> Task:
    if raw.get("task_schema_version", TASK_SCHEMA_VERSION) != TASK_SCHEMA_VERSION:
        raise TaskError("unsupported task_schema_version")
    task_type = raw.get("task_type")
    if task_type not in TASK_TYPES or not task_type:
        raise TaskError(f"invalid task_type: {task_type}")
    category = raw.get("category")
    if category not in CATEGORIES:
        raise TaskError(f"invalid category: {category}")
    if raw.get("difficulty") not in DIFFICULTIES:
        raise TaskError("invalid difficulty")
    if raw.get("target_length") not in LENGTHS:
        raise TaskError("invalid target_length")
    task_id = require_match(str(raw.get("task_id", "")), TASK_RE, "task_id")
    targets = [str(x) for x in raw.get("target_burmese") or []]
    if task_type == "prompted_natural_typing" and not targets:
        raise TaskError("prompted task needs target_burmese")
    if task_type == "free_natural_input" and not raw.get("scenario_en") and not raw.get("scenario_my"):
        raise TaskError("free task needs a scenario")
    if "researcher_notes" in raw or "expected_myanglish" in raw:
        raise TaskError("researcher-only fields must not live in the public task file")
    task = Task(
        task_id=task_id,
        task_type=str(task_type),
        category=str(category),
        difficulty=str(raw.get("difficulty")),
        target_length=str(raw.get("target_length")),
        code_switching_expected=bool(raw.get("code_switching_expected", False)),
        ambiguity_expected=bool(raw.get("ambiguity_expected", False)),
        chat_appropriate=bool(raw.get("chat_appropriate", True)),
        instruction_en=str(raw.get("instruction_en", "")),
        instruction_my=str(raw.get("instruction_my", "")),
        target_burmese=targets,
        scenario_en=str(raw.get("scenario_en", "")),
        scenario_my=str(raw.get("scenario_my", "")),
    )
    assert_no_priming(_flatten(task.public_dict()), where=task.task_id)
    return task


def load_task_bank(path: Path) -> list[Task]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, dict) and "tasks" in payload:
        rows = payload["tasks"]
    elif isinstance(payload, list):
        rows = payload
    else:
        raise TaskError("task bank must be a list or {tasks: [...]}")
    tasks = [task_from_dict(row) for row in rows]
    ids = [task.task_id for task in tasks]
    if len(ids) != len(set(ids)):
        raise TaskError("duplicate task_id in bank")
    return tasks


def assign_tasks(
    tasks: list[Task],
    *,
    prompted_n: int,
    free_n: int,
    seed: int,
) -> list[Task]:
    import random

    rng = random.Random(seed)
    prompted = [t for t in tasks if t.task_type == "prompted_natural_typing"]
    free = [t for t in tasks if t.task_type == "free_natural_input"]
    rng.shuffle(prompted)
    rng.shuffle(free)
    chosen = prompted[:prompted_n] + free[:free_n]
    rng.shuffle(chosen)
    return chosen
