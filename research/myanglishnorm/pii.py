"""Conservative PII checks. Fail closed on release. False positives are reviewable."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable

EMAIL_RE = re.compile(r"[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}", re.I)
PHONE_RE = re.compile(r"(?<!\d)(?:\+?95[\s\-]?)?(?:09|9)[\s\-]?(?:\d[\s\-]?){7,9}(?!\d)")
URL_RE = re.compile(r"https?://|www\.", re.I)
HANDLE_RE = re.compile(r"(?:^|[\s])@[A-Za-z0-9._]{2,}")
ACCOUNT_RE = re.compile(r"(?<!\d)\d[\d\s\-]{8,}\d(?!\d)")
ADDRESS_RE = re.compile(
    r"\b(?:street|road|township|quarter|no\.|house\s*no|apt\.|apartment|avenue)\b",
    re.I,
)

# Participant-facing strings must never include these engine-like spellings.
PRIMING_DENYLIST = frozenset(
    {
        "mingalarpar",
        "mingala par",
        "mingalar par",
        "naykaunglar",
        "nay kaung lar",
        "khinbyar",
        "kyayzubar",
        "kyay zu par",
    }
)

FAIL_KINDS = frozenset({"email", "phone", "url", "handle", "account"})
FLAG_KINDS = frozenset({"address_word", "unexpected_name"})


class PiiError(ValueError):
    pass


@dataclass
class PiiFinding:
    verdict: str
    flags: list[str]
    explanation: str

    def raise_if_fail(self, field: str) -> None:
        if self.verdict == "FAIL":
            raise PiiError(f"{field}: {self.explanation}")


def find_pii_flags(text: str) -> list[str]:
    return scan_text(text).flags


def scan_text(text: str, *, field: str = "text", names_unexpected: bool = False) -> PiiFinding:
    flags: list[str] = []
    if not text:
        return PiiFinding("PASS", [], "empty")
    if EMAIL_RE.search(text):
        flags.append("email")
    if PHONE_RE.search(text):
        flags.append("phone")
    if URL_RE.search(text):
        flags.append("url")
    if HANDLE_RE.search(text):
        flags.append("handle")
    if ACCOUNT_RE.search(text):
        flags.append("account")
    if ADDRESS_RE.search(text):
        flags.append("address_word")
    if names_unexpected and " " in text.strip() and text[:1].isupper() and "@" not in text:
        if not EMAIL_RE.search(text) and re.match(r"^[A-Za-z][A-Za-z .'-]{2,}$", text):
            flags.append("unexpected_name")
    hard = [item for item in flags if item in FAIL_KINDS]
    soft = [item for item in flags if item in FLAG_KINDS]
    if hard:
        return PiiFinding("FAIL", flags, f"{field} failed PII scan: {hard}")
    if soft:
        return PiiFinding("FLAG", flags, f"{field} flagged for review: {soft}")
    return PiiFinding("PASS", [], f"{field} passed")


def find_priming(text: str) -> list[str]:
    lowered = " ".join((text or "").lower().split())
    return [item for item in PRIMING_DENYLIST if item in lowered]


def assert_no_pii(text: str, *, field: str) -> None:
    scan_text(text, field=field).raise_if_fail(field)


def assert_no_priming(texts: Iterable[str], *, where: str) -> None:
    for text in texts:
        hits = find_priming(text)
        if hits:
            raise PiiError(f"{where} contains priming romanization {hits!r}")
