"""Capture enough environment to verify an experiment later."""

from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[2]


def _git_commit() -> str:
    try:
        out = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(REPO),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
        )
        if out.returncode == 0:
            return out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return "unavailable"
    return "unavailable"


def _jvm() -> str:
    try:
        out = subprocess.run(
            ["java", "-version"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
        )
        blob = (out.stderr or out.stdout or "").strip().splitlines()
        return blob[0] if blob else "unavailable"
    except (OSError, subprocess.SubprocessError):
        return "unavailable"


def config_hash(payload: dict[str, Any]) -> str:
    blob = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def environment_record(*, command: str, extra: dict[str, Any] | None = None) -> dict[str, Any]:
    record = {
        "git_commit": _git_commit(),
        "python_version": sys.version.split()[0],
        "jvm_version": _jvm(),
        "os": f"{platform.system()} {platform.release()}",
        "schema_version": "1.0.0",
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "command": command,
        "cwd": os.getcwd(),
        "hardware": "unavailable",
    }
    if extra:
        record.update(extra)
    return record
