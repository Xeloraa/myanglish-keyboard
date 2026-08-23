"""Leakage reports. Flag, do not silently drop."""

from __future__ import annotations

from dataclasses import dataclass, field
from unicodedata import normalize as u_normalize

from .schema import Example
from .splits import SplitSet


@dataclass
class LeakFlag:
    test_id: str
    kind: str
    message: str


@dataclass
class LeakageReport:
    flags: list[LeakFlag] = field(default_factory=list)
    split_kind: str = ""
    n_train: int = 0
    n_dev: int = 0
    n_test: int = 0

    def to_dict(self) -> dict:
        return {
            "split_kind": self.split_kind,
            "n_train": self.n_train,
            "n_dev": self.n_dev,
            "n_test": self.n_test,
            "flag_count": len(self.flags),
            "flags": [item.__dict__ for item in self.flags],
            "notes": "Flags only. No row was removed.",
        }


def _norm_myanglish(text: str) -> str:
    return " ".join(u_normalize("NFC", text).casefold().split())


def report_split_leakage(split: SplitSet) -> LeakageReport:
    report = LeakageReport(
        split_kind=split.kind,
        n_train=len(split.train),
        n_dev=len(split.dev),
        n_test=len(split.test),
    )
    train = split.train
    test = split.test
    train_part = {ex.participant_id or ex.speaker_id for ex in train if ex.participant_id or ex.speaker_id}
    train_sess = {ex.session_id or ex.collection_id for ex in train if ex.session_id or ex.collection_id}
    train_src = {ex.source for ex in train}
    train_lemma = {ex.lemma_key for ex in train}
    train_spell = {(ex.lemma_key, ex.spelling_key) for ex in train}
    train_exact = {ex.myanglish for ex in train}
    train_norm = {_norm_myanglish(ex.myanglish) for ex in train}
    train_refs = {ref for ex in train for ref in ex.gold_strings}

    for ex in test:
        pid = ex.participant_id or ex.speaker_id
        if pid and pid in train_part:
            report.flags.append(LeakFlag(ex.id, "participant", f"participant {pid} also in train"))
        sid = ex.session_id or ex.collection_id
        if sid and sid in train_sess:
            report.flags.append(LeakFlag(ex.id, "session", f"session {sid} also in train"))
        if ex.source in train_src and split.kind.startswith("group_blocked:source"):
            report.flags.append(LeakFlag(ex.id, "source", f"source {ex.source} also in train"))
        if split.kind == "unseen_word" and ex.lemma_key in train_lemma:
            report.flags.append(LeakFlag(ex.id, "target_word", f"lemma {ex.lemma_key} leaked into unseen-word test"))
        if split.kind == "seen_word_unseen_spelling" and (ex.lemma_key, ex.spelling_key) in train_spell:
            report.flags.append(LeakFlag(ex.id, "seen_spelling", "spelling is not unseen"))
        if split.kind == "unseen_word" and ex.lemma_key in train_lemma:
            pass
        if ex.myanglish in train_exact:
            report.flags.append(LeakFlag(ex.id, "exact_myanglish", "exact Myanglish string also in train"))
        if _norm_myanglish(ex.myanglish) in train_norm and ex.myanglish not in train_exact:
            report.flags.append(LeakFlag(ex.id, "normalized_myanglish", "normalized Myanglish also in train"))
        leaked_refs = set(ex.gold_strings) & train_refs
        if leaked_refs and split.kind == "unseen_word":
            report.flags.append(
                LeakFlag(ex.id, "burmese_reference", f"Burmese reference also in train: {sorted(leaked_refs)[:3]}")
            )
        if split.kind == "seen_word_unseen_spelling" and ex.lemma_key in train_lemma:
            # Expected. Flag only if the same spelling slipped through (handled above).
            pass
        elif split.kind.startswith("unseen") is False and ex.lemma_key in train_lemma:
            if split.kind == "unseen_word":
                continue
    return report


def classify_split_item(example: Example, train: list[Example]) -> str:
    lemmas = {ex.lemma_key for ex in train}
    spells = {(ex.lemma_key, ex.spelling_key) for ex in train}
    if example.lemma_key not in lemmas:
        return "UNSEEN_WORD"
    if (example.lemma_key, example.spelling_key) in spells:
        return "SEEN_WORD"
    return "UNSEEN_SPELLING"
