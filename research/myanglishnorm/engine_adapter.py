"""Locate human data and invoke the current-engine CLI without changing ranking."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from . import NO_DATASET_MESSAGE
from .io import discover_jsonl, load_examples, write_engine_tsv
from .metrics import Prediction
from .schema import Example

RESEARCH_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = RESEARCH_ROOT.parent
HUMAN_DIR = RESEARCH_ROOT / "data" / "human"


def human_example_files() -> list[Path]:
    return discover_jsonl(HUMAN_DIR)


def official_dataset_available() -> bool:
    return bool(human_example_files())


def gradle_wrapper() -> Path:
    if os.name == "nt":
        return REPO_ROOT / "gradlew.bat"
    return REPO_ROOT / "gradlew"


def run_engine_adapter(examples: list[Example], work_dir: Path) -> dict[str, Prediction]:
    """Call :research-adapter. Does not modify engine ranking."""
    work_dir.mkdir(parents=True, exist_ok=True)
    tsv_path = work_dir / "engine_input.tsv"
    pred_path = work_dir / "engine_predictions.jsonl"
    write_engine_tsv(tsv_path, examples)
    wrapper = gradle_wrapper()
    if not wrapper.exists():
        raise FileNotFoundError(f"gradle wrapper not found: {wrapper}")
    # Relative paths avoid spaces in this repo's parent folder name.
    rel_tsv = tsv_path.resolve().relative_to(REPO_ROOT)
    rel_pred = pred_path.resolve().relative_to(REPO_ROOT)
    args = [
        str(wrapper),
        ":research-adapter:run",
        "--quiet",
        f"--args={rel_tsv.as_posix()} {rel_pred.as_posix()}",
    ]
    completed = subprocess.run(
        args,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if completed.returncode != 0:
        raise RuntimeError(
            "engine adapter failed:\n"
            f"{completed.stdout}\n{completed.stderr}"
        )
    predictions: dict[str, Prediction] = {}
    with pred_path.open(encoding="utf-8") as handle:
        for line in handle:
            if not line.strip():
                continue
            row = json.loads(line)
            cands = row.get("candidates") or []
            predictions[row["id"]] = Prediction(
                id=row["id"],
                candidates=[str(item["text"]) for item in cands],
                scores=[float(item.get("score", 0.0)) for item in cands],
                latency_ms=row.get("latency_ms"),
            )
    return predictions


def print_no_dataset(stream=None) -> None:
    print(NO_DATASET_MESSAGE, file=stream or sys.stdout)
