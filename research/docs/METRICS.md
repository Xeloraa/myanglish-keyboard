# Evaluation metrics

All metrics are implemented in `myanglishnorm/metrics.py` and do not import Android code.

A system produces an ordered candidate list for each example. Gold is the set of `references[].burmese` strings (Unicode NFC).

## Accuracy / ranking

| Metric | Definition |
|--------|------------|
| Exact Match @1 | 1 if the top candidate equals any gold reference |
| Exact Match @3 | 1 if any of the top 3 equals any gold reference |
| Exact Match @5 | 1 if any of the top 5 equals any gold reference |
| Recall@k | \|gold ∩ top-k\| / \|gold\| |
| MRR | mean of 1/rank of the first matching reference; 0 if absent |
| Candidate coverage | 1 if any gold reference appears anywhere in the candidate list |

EM@k is **any-reference** overlap. Recall@k credits partial coverage of multi-reference items.

## Edit metrics

| Metric | Definition |
|--------|------------|
| CER | Character Levenshtein(pred, ref) / max(1, len(ref)), minimum over gold references, using the top-1 prediction |
| WER | Same formula on whitespace tokens |

Burmese is often written without spaces. In that case WER treats the whole string as one token and is only weakly informative. Prefer CER for unsegmented Burmese. Do not claim a linguistic word error rate unless a segmenter is specified later.

If there is no top-1 prediction, CER/WER use the empty string as the prediction.

## Error Reduction Rate

Identity baseline: treat the raw `myanglish` string as if it were the Burmese prediction.

```
ERR = (CER_identity - CER_system) / CER_identity
```

Undefined when `CER_identity` is 0 (logged as null, not as 100%).

## System-behavior rates

| Metric | Definition |
|--------|------------|
| OOV / vocabulary failure rate | Fraction of items with **zero** candidates |
| Candidate generation failure rate | Candidates exist, but **no** gold reference is among them |
| Ranking failure rate | At least one gold reference is among candidates, but not at rank 1 |
| Ambiguous / multi-reference cases | Items with more than one gold reference, reported separately (success if any reference is in top-k) |

These four buckets are a partition of scored items plus a cross-cutting ambiguous flag:

1. OOV / vocabulary failure (empty list)
2. Candidate generation failure (non-empty, gold missing)
3. Ranking failure (gold present, not top-1)
4. Top-1 exact success (remainder)

Ambiguous items are counted in those buckets **and** summarized on their own.

## Latency

Wall-clock milliseconds per `suggest` call, measured in the engine adapter. Report mean, median, and p50 / p95 / p99 when latencies exist. Hardware is **unavailable** unless recorded. Do not treat a single machine’s latency as a paper result.

## Statistical reporting

Bootstrap percentile CIs of a mean require n ≥ 30 (`myanglishnorm/stats.py`). Paired wins/losses require n ≥ 20. Below that: `INSUFFICIENT DATA FOR STATISTICAL COMPARISON.` No p-values are computed. Unavailable systems print `NOT AVAILABLE` and are never scored as 0.

## Diagnostic scoring

- Exact reference: top-1 equals a specific reference
- Reference set: top-k intersects the gold set (default EM@k)
- Normalized reference: NFC on both sides (always applied)

## Mathematical notes

Let \(G\) be the NFC gold set and \(C_{1:k}\) the top-k NFC candidates.

\[\mathrm{EM}@k = \mathbf{1}[G \cap C_{1:k} \neq \emptyset]\]

\[\mathrm{Recall}@k = |G \cap C_{1:k}| / |G|\]

\[\mathrm{CER} = \min_{r \in G} \mathrm{Lev}(\hat{y}, r) / \max(1, |r|)\]

\[\mathrm{ERR} = (\mathrm{CER}_{\mathrm{id}} - \mathrm{CER}_{\mathrm{sys}}) / \mathrm{CER}_{\mathrm{id}} \quad (\mathrm{undefined\ if\ } \mathrm{CER}_{\mathrm{id}}=0)\]

## What not to report yet

Do not publish these metrics as MyanglishNorm results until `data/human/` exists. Fixture scores are for tooling tests only.

Phase C keeps **OOV / lexicon failure** (empty candidate list) separate from **ranking failure** (gold present but not top-1). `scripts/evaluate_gold_baseline.py` and `scripts/analyze_failures.py` only run on `origin=human` gold. With none, they print `NO HUMAN DATA AVAILABLE` and do not invent scores.

Failure buckets for inspection: OOV, wrong candidate, ranked too low, segmentation, vowel/consonant, spacing, code-switch, ambiguity, typo, context required, phrase, unknown. Outputs omit participant ids.
