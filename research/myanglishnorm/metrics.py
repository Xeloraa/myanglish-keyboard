"""Reusable MyanglishNorm metrics. Android-independent."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, Sequence
from unicodedata import normalize as u_normalize

from .failures import FailureKind, classify_failure
from .schema import Example


def nfc(text: str) -> str:
    return u_normalize("NFC", text)


def levenshtein(left: str, right: str) -> int:
    if left == right:
        return 0
    if not left:
        return len(right)
    if not right:
        return len(left)
    prev = list(range(len(right) + 1))
    for i, lch in enumerate(left, start=1):
        curr = [i]
        for j, rch in enumerate(right, start=1):
            ins = curr[j - 1] + 1
            delete = prev[j] + 1
            sub = prev[j - 1] + (lch != rch)
            curr.append(min(ins, delete, sub))
        prev = curr
    return prev[-1]


def character_error_rate(hypothesis: str, reference: str) -> float:
    ref = nfc(reference)
    hyp = nfc(hypothesis)
    return levenshtein(hyp, ref) / max(1, len(ref))


def token_levenshtein(left: Sequence[str], right: Sequence[str]) -> int:
    if left == right:
        return 0
    if not left:
        return len(right)
    if not right:
        return len(left)
    prev = list(range(len(right) + 1))
    for i, ltok in enumerate(left, start=1):
        curr = [i]
        for j, rtok in enumerate(right, start=1):
            ins = curr[j - 1] + 1
            delete = prev[j] + 1
            sub = prev[j - 1] + (ltok != rtok)
            curr.append(min(ins, delete, sub))
        prev = curr
    return prev[-1]


def word_error_rate(hypothesis: str, reference: str) -> float:
    ref_toks = nfc(reference).split()
    hyp_toks = nfc(hypothesis).split()
    if not ref_toks:
        return 0.0 if not hyp_toks else 1.0
    return token_levenshtein(hyp_toks, ref_toks) / len(ref_toks)


def best_cer(hypothesis: str, references: Sequence[str]) -> float:
    if not references:
        return 1.0
    return min(character_error_rate(hypothesis, ref) for ref in references)


def best_wer(hypothesis: str, references: Sequence[str]) -> float:
    if not references:
        return 1.0
    return min(word_error_rate(hypothesis, ref) for ref in references)


def exact_match_at_k(candidates: Sequence[str], references: Sequence[str], k: int) -> float:
    gold = {nfc(r) for r in references}
    top = [nfc(c) for c in candidates[:k]]
    return 1.0 if gold.intersection(top) else 0.0


def recall_at_k(candidates: Sequence[str], references: Sequence[str], k: int) -> float:
    gold = {nfc(r) for r in references}
    if not gold:
        return 0.0
    top = {nfc(c) for c in candidates[:k]}
    return len(gold.intersection(top)) / len(gold)


def gold_rank(candidates: Sequence[str], references: Sequence[str]) -> int | None:
    gold = {nfc(r) for r in references}
    for index, cand in enumerate(candidates, start=1):
        if nfc(cand) in gold:
            return index
    return None


@dataclass
class Prediction:
    id: str
    candidates: list[str] = field(default_factory=list)
    scores: list[float] = field(default_factory=list)
    latency_ms: float | None = None


@dataclass
class MetricReport:
    n: int
    exact_match_at_1: float
    exact_match_at_3: float
    exact_match_at_5: float
    recall_at_1: float
    recall_at_3: float
    recall_at_5: float
    cer: float
    wer: float
    identity_cer: float
    error_reduction_rate: float | None
    oov_rate: float
    generation_failure_rate: float
    ranking_failure_rate: float
    top1_success_rate: float
    ambiguous_count: int
    ambiguous_em_at_1: float | None
    mean_latency_ms: float | None
    median_latency_ms: float | None
    candidate_count_mean: float
    mrr: float = 0.0
    candidate_coverage: float = 0.0
    lexicon_failure_rate: float = 0.0
    latency_p50_ms: float | None = None
    latency_p95_ms: float | None = None
    latency_p99_ms: float | None = None
    notes: str = ""


def _mean(values: Sequence[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def _median(values: Sequence[float]) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2.0


def percentile(values: Sequence[float], p: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    idx = min(len(ordered) - 1, max(0, int(round((p / 100.0) * (len(ordered) - 1)))))
    return ordered[idx]


def mean_reciprocal_rank(candidates: Sequence[str], references: Sequence[str]) -> float:
    rank = gold_rank(candidates, references)
    if rank is None:
        return 0.0
    return 1.0 / rank


def candidate_coverage(candidates: Sequence[str], references: Sequence[str]) -> float:
    gold = {nfc(r) for r in references}
    have = {nfc(c) for c in candidates}
    return 1.0 if gold and gold.intersection(have) else 0.0


def evaluate(
    examples: Sequence[Example],
    predictions: dict[str, Prediction],
) -> MetricReport:
    if not examples:
        raise ValueError("no examples to evaluate")

    em = {1: [], 3: [], 5: []}
    rec = {1: [], 3: [], 5: []}
    cers: list[float] = []
    wers: list[float] = []
    identity_cers: list[float] = []
    kinds: list[FailureKind] = []
    latencies: list[float] = []
    cand_counts: list[float] = []
    amb_em: list[float] = []
    mrrs: list[float] = []
    coverage: list[float] = []

    for example in examples:
        pred = predictions.get(example.id)
        cands = pred.candidates if pred else []
        cand_counts.append(float(len(cands)))
        gold = example.gold_strings
        top1 = cands[0] if cands else ""
        for k in (1, 3, 5):
            em[k].append(exact_match_at_k(cands, gold, k))
            rec[k].append(recall_at_k(cands, gold, k))
        cers.append(best_cer(top1, gold))
        wers.append(best_wer(top1, gold))
        identity_cers.append(best_cer(example.myanglish, gold))
        kinds.append(classify_failure(cands, gold))
        mrrs.append(mean_reciprocal_rank(cands, gold))
        coverage.append(candidate_coverage(cands, gold))
        if example.is_ambiguous or len(gold) > 1:
            amb_em.append(exact_match_at_k(cands, gold, 1))
        if pred and pred.latency_ms is not None:
            latencies.append(pred.latency_ms)

    n = len(examples)
    identity_cer = _mean(identity_cers)
    system_cer = _mean(cers)
    err = None
    if identity_cer > 0:
        err = (identity_cer - system_cer) / identity_cer

    def rate(kind: FailureKind) -> float:
        return sum(1 for item in kinds if item == kind) / n

    return MetricReport(
        n=n,
        exact_match_at_1=_mean(em[1]),
        exact_match_at_3=_mean(em[3]),
        exact_match_at_5=_mean(em[5]),
        recall_at_1=_mean(rec[1]),
        recall_at_3=_mean(rec[3]),
        recall_at_5=_mean(rec[5]),
        cer=system_cer,
        wer=_mean(wers),
        identity_cer=identity_cer,
        error_reduction_rate=err,
        oov_rate=rate(FailureKind.OOV_VOCABULARY),
        generation_failure_rate=rate(FailureKind.CANDIDATE_GENERATION),
        ranking_failure_rate=rate(FailureKind.RANKING),
        top1_success_rate=rate(FailureKind.TOP1_SUCCESS),
        ambiguous_count=len(amb_em),
        ambiguous_em_at_1=_mean(amb_em) if amb_em else None,
        mean_latency_ms=_mean(latencies) if latencies else None,
        median_latency_ms=_median(latencies) if latencies else None,
        candidate_count_mean=_mean(cand_counts),
        mrr=_mean(mrrs),
        candidate_coverage=_mean(coverage),
        lexicon_failure_rate=rate(FailureKind.OOV_VOCABULARY),
        latency_p50_ms=percentile(latencies, 50) if latencies else None,
        latency_p95_ms=percentile(latencies, 95) if latencies else None,
        latency_p99_ms=percentile(latencies, 99) if latencies else None,
    )


def report_to_dict(report: MetricReport) -> dict:
    return {
        "n": report.n,
        "exact_match_at_1": report.exact_match_at_1,
        "exact_match_at_3": report.exact_match_at_3,
        "exact_match_at_5": report.exact_match_at_5,
        "recall_at_1": report.recall_at_1,
        "recall_at_3": report.recall_at_3,
        "recall_at_5": report.recall_at_5,
        "cer": report.cer,
        "wer": report.wer,
        "identity_cer": report.identity_cer,
        "error_reduction_rate": report.error_reduction_rate,
        "oov_rate": report.oov_rate,
        "generation_failure_rate": report.generation_failure_rate,
        "ranking_failure_rate": report.ranking_failure_rate,
        "top1_success_rate": report.top1_success_rate,
        "ambiguous_count": report.ambiguous_count,
        "ambiguous_em_at_1": report.ambiguous_em_at_1,
        "mean_latency_ms": report.mean_latency_ms,
        "median_latency_ms": report.median_latency_ms,
        "candidate_count_mean": report.candidate_count_mean,
        "mrr": report.mrr,
        "candidate_coverage": report.candidate_coverage,
        "lexicon_failure_rate": report.lexicon_failure_rate,
        "latency_p50_ms": report.latency_p50_ms,
        "latency_p95_ms": report.latency_p95_ms,
        "latency_p99_ms": report.latency_p99_ms,
        "notes": report.notes,
    }


def predictions_from_rows(rows: Iterable[dict]) -> dict[str, Prediction]:
    out: dict[str, Prediction] = {}
    for row in rows:
        cands_in = row.get("candidates") or []
        texts: list[str] = []
        scores: list[float] = []
        if cands_in and isinstance(cands_in[0], dict):
            for item in cands_in:
                texts.append(str(item.get("text", "")))
                scores.append(float(item.get("score", 0.0)))
        else:
            texts = [str(x) for x in cands_in]
        out[str(row["id"])] = Prediction(
            id=str(row["id"]),
            candidates=texts,
            scores=scores,
            latency_ms=row.get("latency_ms"),
        )
    return out
