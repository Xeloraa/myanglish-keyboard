"""Stdlib baseline systems. Unavailable models are never scored as zero."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from .metrics import Prediction, nfc
from .schema import Example

NOT_AVAILABLE = "NOT AVAILABLE"


@dataclass
class SystemResult:
    name: str
    available: bool
    reason: str = ""
    predictions: dict[str, Prediction] = field(default_factory=dict)


def _rank_by_edit(query: str, inventory: list[tuple[str, str]], k: int = 5) -> list[str]:
    """inventory items are (myanglish, burmese)."""
    q = nfc(query).casefold()
    scored = []
    for mya, bur in inventory:
        a, b = q, nfc(mya).casefold()
        # cheap normalized edit
        if a == b:
            dist = 0
        else:
            dist = abs(len(a) - len(b))
            for i in range(min(len(a), len(b))):
                if a[i] != b[i]:
                    dist += 1
        scored.append((dist, bur))
    scored.sort(key=lambda item: item[0])
    out: list[str] = []
    seen = set()
    for _d, bur in scored:
        if bur not in seen:
            seen.add(bur)
            out.append(bur)
        if len(out) >= k:
            break
    return out


def dictionary_only(examples: list[Example], lexicon: dict[str, list[str]]) -> SystemResult:
    if not lexicon:
        return SystemResult("dictionary_only", False, "no lexicon file provided")
    preds = {}
    for ex in examples:
        key = nfc(ex.myanglish).casefold()
        cands = lexicon.get(key) or lexicon.get(ex.myanglish) or []
        preds[ex.id] = Prediction(ex.id, list(cands[:5]))
    return SystemResult("dictionary_only", True, "exact lexicon lookup", preds)


def char_ngram(examples: list[Example], train: list[Example], n: int = 3) -> SystemResult:
    if not train:
        return SystemResult("char_ngram", False, "no training pairs for character n-gram inventory")
    inventory = [(ex.myanglish, ex.primary_burmese) for ex in train if ex.primary_burmese]
    preds = {ex.id: Prediction(ex.id, _rank_by_edit(ex.myanglish, inventory)) for ex in examples}
    return SystemResult("char_ngram", True, f"nearest train Myanglish by crude char distance; n={n} unused beyond inventory", preds)


def edit_distance(examples: list[Example], train: list[Example]) -> SystemResult:
    if not train:
        return SystemResult("edit_distance", False, "no training inventory")
    inventory = [(ex.myanglish, ex.primary_burmese) for ex in train if ex.primary_burmese]
    preds = {ex.id: Prediction(ex.id, _rank_by_edit(ex.myanglish, inventory)) for ex in examples}
    return SystemResult("edit_distance", True, "nearest-neighbour on train Myanglish", preds)


def phonetic_similarity(examples: list[Example], train: list[Example]) -> SystemResult:
    if not train:
        return SystemResult("phonetic_similarity", False, "no training inventory")
    inventory = []
    for ex in train:
        if ex.primary_burmese:
            compact = "".join(ex.myanglish.casefold().split())
            inventory.append((compact, ex.primary_burmese))
    preds = {}
    for ex in examples:
        compact = "".join(ex.myanglish.casefold().split())
        preds[ex.id] = Prediction(ex.id, _rank_by_edit(compact, inventory))
    return SystemResult("phonetic_similarity", True, "space-stripped character similarity, not a linguistic phonetic model", preds)


def transliteration_table(examples: list[Example], table_path: Path | None) -> SystemResult:
    if table_path is None or not table_path.exists() or table_path.stat().st_size == 0:
        return SystemResult(
            "transliteration",
            False,
            "no openly licensed romanization table at the configured path; not downloaded",
        )
    mapping: dict[str, str] = {}
    for line in table_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            mapping[parts[0].strip().casefold()] = parts[1].strip()
    if not mapping:
        return SystemResult("transliteration", False, "romanization table was empty")
    preds = {}
    for ex in examples:
        key = nfc(ex.myanglish).casefold()
        out = mapping.get(key, "")
        preds[ex.id] = Prediction(ex.id, [out] if out else [])
    return SystemResult("transliteration", True, f"table={table_path.name}", preds)


def neural_interface(_examples: list[Example], command: str | None) -> SystemResult:
    if not command:
        return SystemResult(
            "neural",
            False,
            "no neural command configured (set --neural-cmd). Weights are not downloaded.",
        )
    return SystemResult("neural", False, f"neural runner not invoked in this process: {command}")


def engine_via(predict: Callable[[list[Example]], dict[str, Prediction]], examples: list[Example]) -> SystemResult:
    try:
        preds = predict(examples)
    except Exception as exc:
        return SystemResult("myanglish_engine", False, f"engine adapter failed: {exc}")
    return SystemResult("myanglish_engine", True, "current MyanglishEngine.suggest via research-adapter", preds)
