# Phase D audit

**Human examples: 0. NO HUMAN DATA AVAILABLE.**

This audit was written before Phase D code changes. It is not a research result.

## Current architecture

```
collection (engine-free web app)
    → immutable JSONL store (origin=human only in production)
    → ingest_raw (refuses non-human / non-production)
    → annotation overlays (raw never rewritten)
    → second-annotation sample (seeded, blind)
    → disagreement / adjudication
    → QC (flag, do not delete)
    → gold / freeze (content hash, no in-place edit)
    → official eval (top-level data/human/*.jsonl only)
```

Libraries live in `myanglishnorm/` (Python stdlib). The keyboard engine is reached only through `:research-adapter`. Collection and annotation do not import `MyanglishEngine`.

Origin classes stay separate: `human`, `synthetic`, `external`, `generated`, `test_only`.

Official evaluation is fail-closed: empty top-level `data/human/*.jsonl` prints `NO DATASET AVAILABLE — evaluation not run.`

## What is already correct

- Versioned example schema 1.0.0 with multi-reference gold
- Consent is four independent flags; public release cannot exceed research use
- Raw collection rows must remain `unannotated`
- Development writes `origin=test_only`, never `human`
- Official eval ignores subfolders (`gold/`, `frozen/`, `raw/`)
- Fixtures cannot be passed as official human evaluation
- Pipeline states are explicit; gold and rejected are terminal
- Multi-reference is distinct from annotator disagreement
- Leakage reports flag and do not drop rows
- Freeze refuses empty, non-human, and overwrite
- PII scanner returns PASS / FLAG / FAIL
- Release sanitizer fails closed and strips participant/session ids
- Agreement and reports print unavailable messages instead of zeros
- Baseline research suite: 119 tests passing before Phase D edits
- Engine, research-adapter, and Android debug unit tests / assembleDebug passed before Phase D edits

## Problems discovered

1. **Production launch is not blocked** when ethics/contact placeholders remain. `collection/server.py` will bind production if `mode=production` in config.
2. **Malformed JSON** on POST is not mapped to HTTP 400 (`JSONDecodeError` is not in the handler’s except list).
3. **Append-only store is not locked.** Concurrent `ThreadingHTTPServer` writes can interleave lines.
4. **Static handler** could theoretically serve a `.jsonl` if one were placed under `collection/static/`.
5. **No dataset-quality script** and no written train/dev/official-test/diagnostic eligibility policy.
6. **No standardized multi-system interface.** Only the current engine adapter exists. Unavailable models must not be scored as 0.
7. **Metrics lack** MRR, candidate coverage, latency percentiles, and bootstrap / paired comparison helpers.
8. **`evaluate.py` will score any JSONL**, including fixtures, if a researcher points `--gold` at them. Official scripts are gated; the plumbing script is not (by design) and must stay clearly unofficial.
9. **Export to examples uses `.strip()`** on raw Myanglish. Collection records themselves keep exact text; the export step should not normalize away participant spacing.
10. **`source` is the collection-source key.** There is no documented `source_id` alias.
11. **Literature notes** list a few resources but are not structured as citable records.
12. **No experiment configs** for synthetic-vs-natural or tokenization.
13. **`research_report.py`** prints a short zero-data block only; it does not write the 18-section paper-facing report.
14. **No paper template directory.**

## Risks

- A researcher could set `mode=production` before ethics/contact decisions and collect rows that later cannot be published.
- Unofficial `evaluate.py` scores on fixtures could be mistaken for a benchmark if copied into a paper.
- Synthetic or external files accidentally placed as top-level `data/human/*.jsonl` would open official eval — origin checks on those scripts mitigate this, but directory hygiene remains a human duty.
- Character n-gram / edit / phonetic baselines need a candidate inventory. Without train or a lexicon they must report NOT AVAILABLE, not empty-candidate OOV zeros.
- Statistical tests on tiny n are misleading; Phase D must refuse comparison below a documented n.

## Proposed Phase D changes

- Production launch gate (ethics + contact + review status explicit)
- Store write lock; JSON 400; refuse static `.jsonl`
- Ingestion wrapper that QC-flags and never rewrites raw
- Eligibility policy + official split runner + machine-readable leakage
- `dataset_quality.py`, gold builder, baseline interface
- Metric extensions (MRR, coverage, percentiles) and bootstrap helpers
- Synthetic-vs-natural and tokenization experiment scaffolding
- Paper templates and structured literature notes
- Expanded `research_report.py` → `output/RESEARCH_REPORT.md`
- Security and contamination tests

## Explicit data statement

No human participant data exists in this repository. Gold = 0. Frozen versions = 0. Agreement = not available. Official benchmark = not run. Phase D must not manufacture any of those.
