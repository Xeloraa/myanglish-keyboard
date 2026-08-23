# MyanglishNorm roadmap

Phases A–D are infrastructure. Do not start Phase E until it is explicitly requested.

## Phase A — Research infrastructure

**THIS TASK.** Status: implemented in `research/`.

- Versioned example schema
- Annotation guidelines
- Separated data-class directories
- Split generators (seen spelling / unseen spelling / unseen word + grouping)
- Evaluation metrics and failure partition
- Current-engine baseline adapter (no ranker rewrite)
- Dataset, ethics, and reproducibility notes
- Official eval gate when `data/human/` is empty

## Phase B — Human data collection

**Infrastructure: implemented. Participants: 0.**

- Consent and privacy protocol
- Engine-free collection app and task bank
- Immutable raw store + release controls
- Annotation and agreement scaffolding
- Speaker recruitment has **not** started
- No scraping, no fake “human” rows, no silent mixing with synthetic data

## Phase C — Annotation + quality control

**Infrastructure: implemented. Gold rows: 0.**

- Dual annotation sampling (default 10%, seeded, optional oversample)
- Disagreement detection vs multi-reference
- Adjudication overlays
- QC (flag, do not delete)
- Leakage reports
- Dataset freeze (new version only)
- Zawgyi / encoding flags
- No annotations have been performed on human data

## Phase D — Benchmark construction

**Infrastructure: implemented. Official human benchmark file: 0. Scores: NOT RUN.**

- Eligibility policy (train / dev / official test / diagnostic)
- Official participant-blocked splits + leakage JSON
- Dataset quality report
- Gold builder from raw + overlays
- Standardized baselines (engine + stdlib; neural/table NOT AVAILABLE unless supplied)
- Bootstrap / paired-win helpers with minimum-n gates
- Synthetic-vs-natural and tokenization experiment scaffolding
- Paper templates (no findings)
- Production collection launch gate
- Security hardening (JSON 400, store lock, no static JSONL)
- Still no frozen human subset and no published scores

## Phase E — Baseline experiments

Not started.

- Run the current engine and any later systems on the frozen splits
- Report the metrics in `docs/METRICS.md`
- Do not invent numbers before data exist

## Phase F — Synthetic-versus-natural romanization

Not started.

- Compare generated Latinizations with speaker-typed Myanglish
- Keep `origin=synthetic` and `origin=human` apart

## Phase G — Optional downstream Burmese-AI evaluation

Not started.

- Only after a real benchmark exists
- Optional; not required for the normalization paper

## Phase H — Paper preparation

Not started.

- Complete the literature review
- Keep claim language qualified until that review is done
- No “first dataset / first system” wording unless the review supports it
