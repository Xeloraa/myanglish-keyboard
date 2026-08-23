"""Pseudonymous identifier helpers. Never embed personal names."""

from __future__ import annotations

import re
import secrets
import string

PARTICIPANT_RE = re.compile(r"^p_[a-z0-9]{8,20}$")
SESSION_RE = re.compile(r"^s_[a-z0-9]{8,20}$")
RECORD_RE = re.compile(r"^r_[a-z0-9]{8,20}$")
TASK_RE = re.compile(r"^t_[a-z0-9][a-z0-9_]{1,40}$")
ANNOTATOR_RE = re.compile(r"^ann_[a-z0-9]{2,20}$")
BATCH_RE = re.compile(r"^b_[a-z0-9][a-z0-9_]{1,40}$")

_ALPHABET = string.ascii_lowercase + string.digits


class IdError(ValueError):
    pass


def _token(prefix: str, length: int = 12) -> str:
    return prefix + "".join(secrets.choice(_ALPHABET) for _ in range(length))


def new_participant_id() -> str:
    return _token("p_")


def new_session_id() -> str:
    return _token("s_")


def new_record_id() -> str:
    return _token("r_")


def new_release_id() -> str:
    return _token("rel_")


def require_match(value: str, pattern: re.Pattern[str], label: str) -> str:
    text = (value or "").strip()
    if not pattern.match(text):
        raise IdError(f"invalid {label}: {value!r}")
    return text


def looks_identifying(value: str) -> bool:
    """True if a supposed pseudonym looks like a name, email, or handle."""
    text = (value or "").strip()
    if not text:
        return False
    if "@" in text or " " in text:
        return True
    if any(ch in text for ch in "/\\:"):
        return True
    lowered = text.lower()
    if lowered.startswith(("http", "www.")):
        return True
    if re.search(r"\d{6,}", text):
        return True
    return False
