"""Conservative Unicode / Zawgyi flags. Do not auto-convert."""

from __future__ import annotations

from unicodedata import normalize as u_normalize

# Code points that commonly appear in Zawgyi but are unused or rare in Unicode.
ZAWGYI_HINTS = frozenset({0x1033, 0x1034, 0x105A, 0x1060, 0x1061, 0x1062, 0x1063, 0x1064})


def is_valid_utf8_text(text: str) -> bool:
    try:
        text.encode("utf-8")
        return "\ufffd" not in text
    except UnicodeError:
        return False


def zawgyi_hint(text: str) -> bool:
    return any(ord(ch) in ZAWGYI_HINTS for ch in text)


def nfc(text: str) -> str:
    return u_normalize("NFC", text)
