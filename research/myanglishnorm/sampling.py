"""Deterministic double-annotation sampling. Independent of annotation order."""

from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass

from .annotation import AnnotationError


@dataclass(frozen=True)
class SamplingConfig:
    rate: float = 0.10
    seed: int = 13
    oversample_ambiguous: bool = False
    oversample_oov: bool = False
    oversample_short: bool = False
    short_max_chars: int = 4
    oversample_extra_rate: float = 0.10


@dataclass(frozen=True)
class SampledRow:
    record_id: str
    ambiguous: bool = False
    oov: bool = False
    short: bool = False


def _stable_key(record_id: str, seed: int) -> str:
    digest = hashlib.sha256(f"{seed}:{record_id}".encode("utf-8")).hexdigest()
    return digest


def select_double_annotation(
    rows: list[SampledRow],
    config: SamplingConfig,
) -> list[str]:
    if not 0 < config.rate <= 1:
        raise AnnotationError("double annotation rate must be in (0, 1]")
    if not rows:
        return []
    ordered = sorted(rows, key=lambda row: (_stable_key(row.record_id, config.seed), row.record_id))
    rng = random.Random(config.seed)
    ids = [row.record_id for row in ordered]
    rng.shuffle(ids)
    n = max(1, int(round(len(ids) * config.rate)))
    chosen = set(ids[:n])

    def extra(predicate) -> None:
        pool = [row.record_id for row in ordered if predicate(row) and row.record_id not in chosen]
        extra_n = int(round(len(ordered) * config.oversample_extra_rate))
        extra_n = min(len(pool), max(0, extra_n))
        for item in pool[:extra_n]:
            chosen.add(item)

    if config.oversample_ambiguous:
        extra(lambda row: row.ambiguous)
    if config.oversample_oov:
        extra(lambda row: row.oov)
    if config.oversample_short:
        extra(lambda row: row.short)
    return sorted(chosen)
