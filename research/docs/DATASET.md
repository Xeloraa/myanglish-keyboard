# Dataset design

## Purpose

MyanglishNorm is being designed as a **normalization benchmark**: Latin-script Myanglish in, Burmese Unicode out.

The Android keyboard is a collection and deployment instrument. It is not the dataset.

## Unit of annotation

One JSONL row is one typed span:

- `myanglish`: the Latin input
- `references[]`: acceptable Burmese Unicode outputs
- metadata for origin, ambiguity, code-switching, and leakage groups

A single Burmese lemma may have many Latin spellings. Those are separate rows that share `lemma_id`.

A single Latin string may have many Burmese readings. Those live in `references[]` on one row, with `is_ambiguous=true`.

## Versioning

- Schema version lives in `schema/VERSION` and on every row as `schema_version`.
- Current version: **1.0.0**
- Canonical on-disk form: UTF-8 JSONL
- TSV is an interchange form with the same columns

## Origins (do not mix silently)

| origin | Directory | May be used as official test? |
|--------|-----------|-------------------------------|
| `human` | `data/human/` | Yes, after annotation QC (Phase C–D) |
| `synthetic` | `data/synthetic/` | Contrast experiments only |
| `external` | `data/external/` | Only after license review; cite the source |
| `generated` | `data/generated/` | Tooling or contrast only |
| `test_only` | `data/test_only/` | Tooling tests only |

There is **no human dataset in this repository yet**. `NO HUMAN DATA WAS COLLECTED.`

## Phase B collection records

Raw submissions use a separate schema (`collection_schema_version` 1.0.0). They are not Phase A benchmark examples until annotation + export.

Optional Phase A fields added without breaking 1.0.0 fixtures: `participant_id`, `session_id`, `task_id`, `task_type`, `annotation_status`, consent flags.

Human pipeline folders: `data/human/raw`, `annotated`, `adjudicated`, `gold`, `frozen`, `release`. Official eval still reads only top-level `data/human/*.jsonl`.

Phase C adds optional `pipeline_status`, `phenomena`, and `ambiguity_class` on examples. Frozen versions are content-hashed and must not be edited in place.

Phase D documents official-test eligibility and adds quality / baseline / experiment runners. `source` is the collection source id (`Example.source_id` alias). NFC Myanglish is derived (`myanglish_nfc`); raw collection text is not rewritten.

## What is not in the release candidate

- Keyboard lexicon rows are development mappings, not speaker-collected Myanglish.
- MOW-derived compounds in the engine are third-party derived data. They are not MyanglishNorm items.
- `test_only/examples.jsonl` is a fixture file for scripts.

## Identifiers

Use opaque ids (`mn_000001`, `ann_01`, `spk_01`, `lemma_mingalarpar`). Never embed a person’s name or account.

## Current contents

| Path | Status |
|------|--------|
| `data/human/` | Empty (placeholder + template) |
| `data/synthetic/` | Empty |
| `data/external/` | Empty |
| `data/generated/` | Empty |
| `data/test_only/examples.jsonl` | 7 tooling fixtures |
