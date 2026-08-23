"""Leakage-aware split generation."""

from __future__ import annotations

import random
from collections import defaultdict
from dataclasses import dataclass
from typing import Iterable, Sequence

from .schema import Example

GROUP_FIELDS = {
    "lemma": lambda ex: ex.lemma_key,
    "annotator": lambda ex: ex.annotator_id,
    "source": lambda ex: ex.source,
    "collection": lambda ex: ex.collection_id or ex.source,
    "speaker": lambda ex: ex.speaker_id or ex.participant_id or ex.annotator_id,
    "participant": lambda ex: ex.participant_id or ex.speaker_id or ex.annotator_id,
    "session": lambda ex: ex.session_id or ex.collection_id,
}


@dataclass
class SplitSet:
    train: list[Example]
    dev: list[Example]
    test: list[Example]
    kind: str
    notes: str


def _assign_groups(
    groups: Sequence[str],
    seed: int,
    train_ratio: float,
    dev_ratio: float,
) -> dict[str, str]:
    rng = random.Random(seed)
    ordered = list(groups)
    rng.shuffle(ordered)
    n = len(ordered)
    n_train = int(n * train_ratio)
    n_dev = int(n * dev_ratio)
    if n >= 3:
        n_train = max(1, n_train)
        n_dev = max(1, n_dev)
        if n_train + n_dev >= n:
            n_train = max(1, n - 2)
            n_dev = 1
    assignment: dict[str, str] = {}
    for i, key in enumerate(ordered):
        if i < n_train:
            assignment[key] = "train"
        elif i < n_train + n_dev:
            assignment[key] = "dev"
        else:
            assignment[key] = "test"
    return assignment


def group_blocked_split(
    examples: Sequence[Example],
    group_by: str,
    seed: int = 13,
    train_ratio: float = 0.8,
    dev_ratio: float = 0.1,
) -> SplitSet:
    if group_by not in GROUP_FIELDS:
        raise ValueError(f"unknown group_by: {group_by}")
    key_fn = GROUP_FIELDS[group_by]
    buckets: dict[str, list[Example]] = defaultdict(list)
    for example in examples:
        buckets[key_fn(example)].append(example)
    assignment = _assign_groups(list(buckets), seed, train_ratio, dev_ratio)
    out = SplitSet(train=[], dev=[], test=[], kind=f"group_blocked:{group_by}", notes="")
    for key, rows in buckets.items():
        split = assignment[key]
        getattr(out, split).extend(rows)
    out.notes = (
        "Random row splits leak alternate spellings and annotator style. "
        f"All rows sharing {group_by} stay on one side."
    )
    return out


def _by_lemma(examples: Sequence[Example]) -> dict[str, list[Example]]:
    buckets: dict[str, list[Example]] = defaultdict(list)
    for example in examples:
        buckets[example.lemma_key].append(example)
    return buckets


def seen_word_seen_spelling(
    examples: Sequence[Example],
    seed: int = 13,
) -> SplitSet:
    """Same (lemma, spelling) may appear in train and test when duplicated.

    With unique rows, this falls back to putting each unique pair entirely
    in one split via grouping, then copies a train pair into test only when
    a duplicate spelling exists. For unique-row datasets, train/dev/test
    share lemmas that have a single spelling by placing the same pair in
    train and marking test as empty of novel pairs — we instead hold out
    nothing novel: test is a sample of pairs that also occur in train.
    """
    rng = random.Random(seed)
    pairs: dict[tuple[str, str], list[Example]] = defaultdict(list)
    for example in examples:
        pairs[(example.lemma_key, example.spelling_key)].append(example)

    train, dev, test = [], [], []
    for _key, rows in pairs.items():
        if len(rows) >= 3:
            rng.shuffle(rows)
            train.append(rows[0])
            dev.append(rows[1])
            test.extend(rows[2:])
        elif len(rows) == 2:
            train.append(rows[0])
            test.append(rows[1])
        else:
            train.append(rows[0])
            # Unique pair: also listed in test so the view is non-empty,
            # documenting that this split measures memorization of seen pairs.
            test.append(rows[0])

    if len(train) >= 2 and not dev:
        dev.append(train.pop())

    return SplitSet(
        train=train,
        dev=dev,
        test=test,
        kind="seen_word_seen_spelling",
        notes=(
            "Test items reuse a (lemma, spelling) pair that is also in train. "
            "This measures in-vocabulary memorization, not spelling generalization."
        ),
    )


def seen_word_unseen_spelling(
    examples: Sequence[Example],
    seed: int = 13,
) -> SplitSet:
    rng = random.Random(seed)
    train, dev, test = [], [], []
    leftover = []
    for lemma, rows in _by_lemma(examples).items():
        spellings: dict[str, list[Example]] = defaultdict(list)
        for example in rows:
            spellings[example.spelling_key].append(example)
        keys = list(spellings)
        rng.shuffle(keys)
        if len(keys) >= 2:
            train.extend(spellings[keys[0]])
            test.extend(spellings[keys[-1]])
            for mid in keys[1:-1]:
                leftover.extend(spellings[mid])
        else:
            leftover.extend(rows)
            _ = lemma

    rng.shuffle(leftover)
    if leftover:
        dev.extend(leftover[: max(1, len(leftover) // 5)])
        train.extend(leftover[len(dev) :])

    return SplitSet(
        train=train,
        dev=dev,
        test=test,
        kind="seen_word_unseen_spelling",
        notes=(
            "Test spellings are held out for lemmas that still appear in train. "
            "Lemmas with only one spelling cannot enter this test set."
        ),
    )


def unseen_word_split(
    examples: Sequence[Example],
    seed: int = 13,
    train_ratio: float = 0.8,
    dev_ratio: float = 0.1,
) -> SplitSet:
    split = group_blocked_split(
        examples,
        group_by="lemma",
        seed=seed,
        train_ratio=train_ratio,
        dev_ratio=dev_ratio,
    )
    split.kind = "unseen_word"
    split.notes = (
        "No lemma_id / primary Burmese string in test appears in train or dev. "
        "Use this for word-level generalization and OOV analysis."
    )
    return split


def split_kinds() -> dict[str, callable]:
    return {
        "seen_word_seen_spelling": seen_word_seen_spelling,
        "seen_word_unseen_spelling": seen_word_unseen_spelling,
        "unseen_word": unseen_word_split,
    }


def apply_named_split(
    examples: Sequence[Example],
    kind: str,
    seed: int = 13,
    group_by: str | None = None,
) -> SplitSet:
    if kind == "group_blocked":
        if not group_by:
            raise ValueError("group_blocked requires group_by")
        return group_blocked_split(examples, group_by=group_by, seed=seed)
    builders = split_kinds()
    if kind not in builders:
        raise ValueError(f"unknown split kind: {kind}")
    return builders[kind](examples, seed=seed)
