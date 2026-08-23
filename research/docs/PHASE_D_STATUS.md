# Phase D status

Infrastructure is ready for legitimate human data. **No human data were collected or invented.** Official evaluation still prints `NO DATASET AVAILABLE — evaluation not run.`

Do not start Phase E.

## What changed

- Audit written (`PHASE_D_AUDIT.md`)
- Production collection refuses launch until ethics/contact/review fields are explicit
- Store append is locked; malformed JSON → 400; static `.jsonl` / symlinks forbidden
- Ingest wrapper QC-flags and copies raw text without rewriting it
- Official split eligibility + participant-blocked split runner + leakage JSON
- Dataset quality report (zero-data safe)
- Gold builder from raw + overlays
- Standardized baselines; missing deps print `NOT AVAILABLE`, never 0.0
- Metrics: MRR, coverage, lexicon-failure alias, latency percentiles
- Bootstrap CI and paired wins with minimum-n gates
- Synthetic-vs-natural and tokenization experiment scaffolding
- Paper templates without findings
- Structured literature notes (verify before citing)
- `research_report.py` writes `output/RESEARCH_REPORT.md` with 18 placeholder sections

## Files created (selected)

- `research/docs/PHASE_D_AUDIT.md`, `PHASE_D_STATUS.md`, `EXPERIMENT_REPRODUCIBILITY.md`, `ANNOTATION_WORKFLOW.md`
- `research/guidelines/SPLIT_ELIGIBILITY.md`
- `research/myanglishnorm/{launch_gate,eligibility,quality,stats,baselines,envinfo,phenomenon_breakdown}.py`
- `research/scripts/{dataset_quality,build_gold,official_splits,run_baselines,ingest_human,benchmark_infra,reproduce_experiment}.py`
- `research/experiments/synthetic_vs_natural/**`, `research/experiments/tokenization/**`
- `research/paper/**`
- `research/data/external/romanization/README.md`
- `research/tests/test_phase_d_*.py`

## Files modified (selected)

- `collection/server.py`, `collection/config.json`
- `myanglishnorm/{metrics,store,export,schema,report,failure_analysis}.py`
- `scripts/{research_report,analyze_failures}.py`
- `research/README.md`, `ROADMAP.md`, ethics/dataset/splits/metrics/reproducibility/data-statement/dataset-card, `LITERATURE_NOTES.md`

Android UI, engine ranking, and vocabulary were not changed.

## Tests

`python research/tests/run_tests.py` — **143 passed** (119 before Phase D).

## Builds

`.\gradlew.bat :engine:test :research-adapter:test :android:testDebugUnitTest :android:assembleDebug` — passed.

## Security review

- Production launch blocked on placeholder ethics/contact/review
- Path traversal / raw routes do not expose submissions
- Oversized and malformed JSON → 400
- Admin stats require token
- Concurrent append locked
- Static handler refuses `.jsonl` and symlinks
- No analytics, fingerprinting, or IME telemetry added

## Performance (engineering only, fixtures)

From `benchmark_infra.py` on this machine (not a paper result):

- annotation/fixture load ≈ 1.0 ms for 7 fixture rows
- evaluate throughput ≈ 0.5 ms for those fixtures
- memory: unavailable
- engine lookup latency: NOT RUN on human gold
- ingestion throughput: NOT RUN

## Remaining human decisions

Ethics approval, contact fields, institutional/legal review status, recruitment, hosting, withdrawal process, whether any external table/corpus may be used, when to freeze a version.

## Next step

Phase E (measured baselines on a **frozen human** set) only after real consented data exist. Do not collect data automatically.
