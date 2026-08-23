"""Cautious statistics. Never invent significance on tiny n."""

from __future__ import annotations

import random
from dataclasses import dataclass

INSUFFICIENT = "INSUFFICIENT DATA FOR STATISTICAL COMPARISON."
MIN_N_CI = 30
MIN_N_PAIRED = 20


@dataclass
class BootstrapCI:
    n: int
    mean: float
    low: float
    high: float
    n_boot: int
    seed: int
    notes: str


def bootstrap_mean_ci(
    values: list[float],
    *,
    n_boot: int = 1000,
    seed: int = 13,
    min_n: int = MIN_N_CI,
) -> BootstrapCI | None:
    if len(values) < min_n:
        return None
    rng = random.Random(seed)
    n = len(values)
    means = []
    for _ in range(n_boot):
        sample = [values[rng.randrange(n)] for _ in range(n)]
        means.append(sum(sample) / n)
    means.sort()
    lo = means[int(0.025 * (n_boot - 1))]
    hi = means[int(0.975 * (n_boot - 1))]
    return BootstrapCI(
        n=n,
        mean=sum(values) / n,
        low=lo,
        high=hi,
        n_boot=n_boot,
        seed=seed,
        notes="Percentile bootstrap of the mean. Not a claim of population inference.",
    )


@dataclass
class PairedWins:
    n: int
    a_wins: int
    b_wins: int
    ties: int
    notes: str


def paired_wins(a_correct: list[bool], b_correct: list[bool]) -> PairedWins | None:
    if len(a_correct) != len(b_correct) or len(a_correct) < MIN_N_PAIRED:
        return None
    a_w = b_w = ties = 0
    for a, b in zip(a_correct, b_correct):
        if a and not b:
            a_w += 1
        elif b and not a:
            b_w += 1
        else:
            ties += 1
    return PairedWins(
        n=len(a_correct),
        a_wins=a_w,
        b_wins=b_w,
        ties=ties,
        notes="Per-example exact-match wins/losses. No p-value is computed.",
    )
