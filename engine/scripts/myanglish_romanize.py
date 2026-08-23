# Project-authored Burmese → user-style Myanglish romanizer.
# This is NOT MLCTS and is NOT copied from mya2rom (CC BY-SA).
# Rules follow this project's existing hand-curated spellings.
from __future__ import annotations

CONSONANT = {
    "\u1000": "k",
    "\u1001": "kh",
    "\u1002": "g",
    "\u1003": "gh",
    "\u1004": "ng",
    "\u1005": "s",
    "\u1006": "hs",
    "\u1007": "z",
    "\u1008": "j",
    "\u1009": "ny",
    "\u100a": "ny",
    "\u100b": "t",
    "\u100c": "ht",
    "\u100d": "d",
    "\u100e": "dh",
    "\u100f": "n",
    "\u1010": "t",
    "\u1011": "ht",
    "\u1012": "d",
    "\u1013": "dh",
    "\u1014": "n",
    "\u1015": "p",
    "\u1016": "ph",
    "\u1017": "b",
    "\u1018": "b",
    "\u1019": "m",
    "\u101a": "y",
    "\u101b": "y",
    "\u101c": "l",
    "\u101d": "w",
    "\u101e": "th",
    "\u101f": "h",
    "\u1020": "l",
    "\u1021": "ah",
}

INDEPENDENT = {
    "\u1023": "i",
    "\u1024": "ii",
    "\u1025": "u",
    "\u1026": "uu",
    "\u1027": "e",
    "\u1029": "o",
    "\u102a": "au",
}

# Medials applied after the onset.
MEDIAL = {
    "\u103b": "y",  # ျ
    "\u103c": "y",  # ြ  — project uses ky/py/my, not kr/pr
    "\u103d": "w",  # ွ
    "\u103e": "h",  # ှ
}

ASAT = "\u103a"
VIRAMA = "\u1039"
VISARGA = "\u1038"
ANUSVARA = "\u1036"
DOT_BELOW = "\u1037"
TALL_AA = "\u102b"
AA = "\u102c"

VOWEL_MARKS = {
    "\u102d",
    "\u102e",
    "\u102f",
    "\u1030",
    "\u1031",
    "\u1032",
    TALL_AA,
    AA,
}


def _is_consonant(ch: str) -> bool:
    return ch in CONSONANT


def split_syllables(text: str) -> list[str] | None:
    """Split a Myanmar word into syllables. None if the script looks unsafe."""
    if not text or any(ch.isspace() for ch in text):
        return None
    if not any("\u1000" <= ch <= "\u109f" for ch in text):
        return None
    if any(ch == VIRAMA for ch in text):
        return None
    extra = {"\u1040", "\u1041", "\u1042", "\u1043", "\u1044", "\u1045", "\u1046", "\u1047", "\u1048", "\u1049"}
    if any(ch in extra for ch in text):
        return None
    syllables: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch not in CONSONANT and ch not in INDEPENDENT:
            return None
        start = i
        i += 1
        while i < n and (text[i] in MEDIAL or text[i] in VOWEL_MARKS or text[i] in {ANUSVARA, DOT_BELOW, VISARGA}):
            i += 1
        if i < n and text[i] in CONSONANT and i + 1 < n and text[i + 1] == ASAT:
            i += 2
            while i < n and text[i] in {DOT_BELOW, VISARGA}:
                i += 1
        syllables.append(text[start:i])
    if not syllables:
        return None
    return syllables


def _onset(cluster: str) -> tuple[str, str]:
    """Return (roman_onset, remainder)."""
    if not cluster:
        return "", ""
    first = cluster[0]
    if first in INDEPENDENT:
        return INDEPENDENT[first], cluster[1:]
    if first not in CONSONANT:
        return "", cluster
    onset = CONSONANT[first]
    i = 1
    medials = []
    while i < len(cluster) and cluster[i] in MEDIAL:
        medials.append(cluster[i])
        i += 1
    # Project-style medial folding.
    if "\u103b" in medials or "\u103c" in medials:
        if onset == "k":
            onset = "ky"
        elif onset == "kh":
            onset = "chy"
        elif onset == "g":
            onset = "gy"
        elif onset == "s":
            onset = "sy"
        elif onset == "hs":
            onset = "ch"
        elif onset == "p":
            onset = "py"
        elif onset == "ph":
            onset = "phy"
        elif onset == "b":
            onset = "by"
        elif onset == "m":
            onset = "my"
        elif onset == "l":
            onset = "ly"
        elif onset == "ht":
            onset = "hty"
        elif onset == "n":
            onset = "ny"
        elif onset.endswith("y"):
            pass
        else:
            onset = onset + "y"
    if "\u103d" in medials:
        if not onset.endswith("w"):
            onset = onset + "w"
    if "\u103e" in medials:
        if onset.startswith("n"):
            onset = "hn" + onset[1:]
        elif onset.startswith("m"):
            onset = "hm" + onset[1:]
        elif onset.startswith("l"):
            onset = "hl" + onset[1:]
        elif onset.startswith("y") or onset == "y":
            onset = "sh" if onset == "y" else "h" + onset
        elif onset == "ng":
            onset = "hng"
        else:
            onset = "h" + onset
    return onset, cluster[i:]


def _coda_and_vowel(rest: str) -> str | None:
    """Romanize vowel + optional killed final. None if unsupported."""
    if not rest:
        return "a"
    marks = []
    final = ""
    i = 0
    while i < len(rest):
        ch = rest[i]
        if ch in VOWEL_MARKS or ch == ANUSVARA or ch == DOT_BELOW or ch == VISARGA:
            marks.append(ch)
            i += 1
            continue
        if _is_consonant(ch):
            if i + 1 < len(rest) and rest[i + 1] == ASAT:
                final = CONSONANT[ch]
                i += 2
                continue
            return None
        if ch == ASAT:
            # Bare asat after a vowel is unusual; reject.
            return None
        return None
    has = set(marks)
    vowel = "a"
    if "\u1031" in has and (AA in has or TALL_AA in has):
        vowel = "aw"
    elif "\u102d" in has and "\u102f" in has:
        vowel = "o"
    elif "\u1031" in has:
        vowel = "ay"
    elif "\u1032" in has:
        vowel = "ae"
    elif AA in has or TALL_AA in has:
        vowel = "ar"
    elif "\u102e" in has:
        vowel = "i"
    elif "\u102d" in has:
        vowel = "i"
    elif "\u1030" in has:
        vowel = "u"
    elif "\u102f" in has:
        vowel = "u"
    elif ANUSVARA in has and not final:
        vowel = "an"
    if ANUSVARA in has and final:
        return None
    if DOT_BELOW in has and vowel == "a":
        vowel = "e"
    out = vowel + final
    # Project drops visarga as a letter; it is a tone mark.
    return out


def romanize_syllable(syl: str) -> str | None:
    onset, rest = _onset(syl)
    if not onset:
        return None
    vowel = _coda_and_vowel(rest)
    if vowel is None:
        return None
    # Inherent "ah" + vowel: အ + ာ = ahar, but project uses "ah" / "a".
    if onset == "ah":
        if vowel == "a":
            return "ah"
        if vowel.startswith("a"):
            return "ah" + vowel[1:]
        return "ah" + vowel
    # k + y medial already folded; avoid kya + a = kyaa unless vowel needs it.
    if vowel == "a":
        return onset
    return onset + vowel


def romanize_word(text: str) -> str | None:
    syllables = split_syllables(text)
    if not syllables:
        return None
    parts = []
    for syl in syllables:
        piece = romanize_syllable(syl)
        if not piece or not piece.isalpha() or not piece.islower():
            # romanize_syllable returns lowercase ascii already
            if not piece or not piece.isalpha():
                return None
        parts.append(piece.lower())
    pattern = "".join(parts)
    if not pattern.isalpha() or not pattern.islower():
        return None
    return pattern
