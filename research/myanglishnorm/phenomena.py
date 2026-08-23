"""Controlled spelling-phenomenon labels. Not exhaustive."""

from __future__ import annotations

PHENOMENA = frozenset(
    {
        "vowel_variation",
        "consonant_variation",
        "doubled_letters",
        "omitted_letters",
        "inserted_letters",
        "phonetic_spelling",
        "syllable_boundary_variation",
        "spacing_variation",
        "merged_words",
        "separated_words",
        "abbreviation",
        "english_code_switch",
        "burmese_english_code_switch",
        "typo",
        "repeated_character",
        "punctuation_variation",
        "colloquial_spelling",
        "ambiguous_pronunciation",
        "unknown_other",
    }
)


class PhenomenonError(ValueError):
    pass


def normalize_phenomena(values: list[str] | None, other_note: str = "") -> list[str]:
    labels = []
    for item in values or []:
        key = str(item).strip()
        if not key:
            continue
        if key not in PHENOMENA:
            raise PhenomenonError(f"unknown phenomenon: {key}")
        labels.append(key)
    if "unknown_other" in labels and not (other_note or "").strip():
        raise PhenomenonError("unknown_other requires a researcher note")
    return sorted(set(labels))
