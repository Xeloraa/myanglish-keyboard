# MyanglishNorm research

Working title: **MyanglishNorm: A Benchmark for Natural Burmese Latin-Script Normalization**

The keyboard in this repository is a **research instrument**, not the dataset.

## Research question (current, not frozen)

How do Myanmar speakers naturally represent Burmese using Latin characters (Myanglish), and how effectively can computational systems normalize those naturally occurring forms into Burmese Unicode?

This wording may change after a full literature review (register, unit of analysis, punctuation scope). See `docs/COLLECTION_METHODOLOGY.md`.

## Status labels

| Label | Meaning |
|-------|---------|
| **IMPLEMENTED** | Code and docs exist |
| **NOT YET IMPLEMENTED** | Later phase |
| **REQUIRES HUMAN APPROVAL** | Do not launch until a person decides |
| **REQUIRES REAL PARTICIPANTS** | Cannot proceed with infrastructure alone |
| **NOT A RESEARCH RESULT** | Engineering only |

**No human participant data has been collected yet.**

`NO HUMAN DATA WAS COLLECTED.`

## IMPLEMENTED

- Phase A: schema 1.0.0, splits, metrics, engine baseline gate, origin-separated data dirs
- Phase B: consent flow, collection web app (engine-free), task bank, raw/annotated/adjudicated/release folders, annotation overlay UI, IAA scaffolding, fail-closed release sanitizer, researcher dashboard CLI, participant/session/source-disjoint splits
- Phase C: pipeline states, phenomena labels, blind second-annotation sampling, agreement (set/Jaccard/char; kappa secondary), adjudication UI, QC flags, leakage reports, freeze+hash, dataset card / data statement, research_report / reproduce_dataset, gold-only engine probe
- Phase D: eligibility + official splits, dataset quality, baseline interface, MRR/coverage/percentiles, bootstrap gates, synthetic-vs-natural / tokenization scaffolding, paper templates, production launch gate, security tests

Official baseline evaluation still prints `NO DATASET AVAILABLE — evaluation not run.` while `data/human/*.jsonl` is empty.

## NOT YET IMPLEMENTED / NOT YET AVAILABLE

- Annotation of real speaker rows (none exist)
- Official top-level frozen human benchmark file (Phase D ready, data = 0)
- Phase E–H measured experiments and paper
- Neural weights / romanization table (optional; NOT AVAILABLE until supplied)
- Neural / LLM normalizers (intentionally out of scope)

## REQUIRES HUMAN APPROVAL

Ethics/consent policy, contact placeholders, institutional/legal review status (`ethics_launch_approved`), hosting, recruitment, withdrawal process, whether any later external corpus may be used (`origin=external` only). Production collection **refuses to launch** until those fields are explicit.

## REQUIRES REAL PARTICIPANTS

Every empirical claim about how people type Myanglish.

## NOT A RESEARCH RESULT

Task-bank prompts, tooling tests, development-store rows, engine fixture scores.

## Layout

```
research/
  collection/     Participant web app (no engine)
  annotation/     Researcher overlay UI (local file)
  data/human/     raw / annotated / adjudicated / gold / frozen / release (empty)
  myanglishnorm/  Libraries (stdlib)
  scripts/        Validate, split, evaluate, ingest, release, dashboard, quality, baselines
  experiments/    Synthetic-vs-natural and tokenization scaffolding (not run)
  paper/          Templates only
```

## What exists vs what was measured

| Question | Answer today |
|----------|----------------|
| What exists? | Research infrastructure Phases A–D |
| What data exists? | Human 0, gold 0, fixtures only (`test_only`) |
| What was measured? | Nothing official |
| How do I reproduce? | `docs/EXPERIMENT_REPRODUCIBILITY.md` |
| How do I contribute data? | Collection app after ethics launch; never drop files into `data/human/` as fixtures |
| How do I avoid contaminating the benchmark? | Keep origins separate; official eval reads only top-level `data/human/*.jsonl` |

## Collection tasks

- **Task A** — prompted natural typing (Burmese shown; no romanization)
- **Task B** — free natural input (scenario; participant supplies Burmese meaning)

## Current limitations

Same as Phase A, plus: the collection app is local-first and not a deployed hosted study.

Do not cite this repository as evidence that speakers have been studied.
