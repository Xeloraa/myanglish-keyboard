"""Per-phenomenon scores. Empty categories are omitted, never zero-filled."""

from __future__ import annotations

from collections import defaultdict

from .metrics import Prediction, evaluate, report_to_dict
from .schema import Example

CATEGORY_RULES = (
    ("vowels", lambda ex: "vowel_variation" in ex.phenomena),
    ("consonants", lambda ex: "consonant_variation" in ex.phenomena),
    ("aspirated_sounds", lambda ex: "aspirated_sound" in ex.phenomena),
    ("final_consonants", lambda ex: "final_consonant" in ex.phenomena),
    ("tone_phonological_ambiguity", lambda ex: "ambiguous_pronunciation" in ex.phenomena or ex.ambiguity_class == "ambiguous"),
    ("omitted_vowels", lambda ex: "omitted_letters" in ex.phenomena),
    ("alternative_spellings", lambda ex: "phonetic_spelling" in ex.phenomena or bool(ex.alternate_myanglish)),
    ("shortened_spellings", lambda ex: "abbreviation" in ex.phenomena),
    ("repeated_letters", lambda ex: "repeated_character" in ex.phenomena or "doubled_letters" in ex.phenomena),
    ("no_spaces", lambda ex: "merged_words" in ex.phenomena or (" " not in ex.myanglish and len(ex.myanglish) > 6)),
    ("word_boundaries", lambda ex: "spacing_variation" in ex.phenomena or "separated_words" in ex.phenomena or "syllable_boundary_variation" in ex.phenomena),
    ("particles", lambda ex: "particle" in ex.phenomena),
    ("colloquial_forms", lambda ex: "colloquial_spelling" in ex.phenomena),
    ("typos", lambda ex: "typo" in ex.phenomena),
    ("code_switching", lambda ex: ex.is_code_switched or "english_code_switch" in ex.phenomena or "burmese_english_code_switch" in ex.phenomena),
    ("english_loanwords", lambda ex: "english_loanword" in ex.phenomena),
    ("names", lambda ex: ex.is_name),
    ("short_ambiguous_tokens", lambda ex: len(ex.myanglish.replace(" ", "")) <= 4 and (ex.is_ambiguous or ex.ambiguity_class in {"ambiguous", "multi_reference"})),
    ("oov", lambda ex: bool(ex.is_oov)),
    ("multi_syllable_words", lambda ex: ex.is_multiword or "syllable_boundary_variation" in ex.phenomena or len(ex.myanglish.split()) >= 2),
)


def breakdown(examples: list[Example], predictions: dict[str, Prediction]) -> dict:
    out = {}
    for name, rule in CATEGORY_RULES:
        subset = [ex for ex in examples if rule(ex)]
        if not subset:
            continue
        report = evaluate(subset, predictions)
        payload = report_to_dict(report)
        payload["category"] = name
        payload["n"] = len(subset)
        out[name] = payload
    return out


def counts_only(examples: list[Example]) -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for name, rule in CATEGORY_RULES:
        n = sum(1 for ex in examples if rule(ex))
        if n:
            counts[name] = n
    return dict(counts)
