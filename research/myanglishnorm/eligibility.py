"""Which gold rows may enter train / dev / official test / diagnostic test."""

from __future__ import annotations

from .schema import Example

# Official test: decided gold with a usable reference set.
# MULTI_REFERENCE is eligible (several valid answers).
# AMBIGUOUS / UNRESOLVED are diagnostic only — do not force a single answer.
# REJECTED never enters any split.

OFFICIAL_TEST_STATUSES = frozenset({"confirmed", "probable"})
OFFICIAL_TEST_AMBIGUITY = frozenset({"clear", "multi_reference", ""})
TRAIN_DEV_STATUSES = frozenset({"confirmed", "probable", "ambiguous"})
TRAIN_DEV_AMBIGUITY = frozenset({"clear", "multi_reference", "ambiguous", ""})
DIAGNOSTIC_STATUSES = frozenset({"confirmed", "probable", "ambiguous", "unresolved"})


def _human_gold(example: Example) -> bool:
    if example.origin != "human":
        return False
    if example.pipeline_status not in {"", "gold"}:
        return False
    if example.annotation_status in {"", "unannotated", "rejected"}:
        return False
    if example.research_use_allowed is False:
        return False
    return bool(example.references)


def eligible_for_train(example: Example) -> bool:
    if not _human_gold(example):
        return False
    if example.annotation_status not in TRAIN_DEV_STATUSES:
        return False
    amb = example.ambiguity_class or ("ambiguous" if example.is_ambiguous else "clear")
    return amb in TRAIN_DEV_AMBIGUITY


def eligible_for_dev(example: Example) -> bool:
    return eligible_for_train(example)


def eligible_for_official_test(example: Example) -> bool:
    if not _human_gold(example):
        return False
    if example.annotation_status not in OFFICIAL_TEST_STATUSES:
        return False
    amb = example.ambiguity_class or ("ambiguous" if example.is_ambiguous else "clear")
    if amb in {"ambiguous", "unresolved"}:
        return False
    return amb in OFFICIAL_TEST_AMBIGUITY


def eligible_for_diagnostic(example: Example) -> bool:
    if example.origin != "human":
        return False
    if example.annotation_status == "rejected":
        return False
    if example.research_use_allowed is False:
        return False
    return example.annotation_status in DIAGNOSTIC_STATUSES or example.is_oov or example.is_code_switched


def split_role(example: Example) -> str:
    if example.origin != "human":
        return "excluded_non_human"
    if example.annotation_status == "rejected":
        return "excluded_rejected"
    if eligible_for_official_test(example):
        return "official_test_or_train"
    if eligible_for_train(example):
        return "train_dev_only"
    if eligible_for_diagnostic(example):
        return "diagnostic"
    return "excluded"
