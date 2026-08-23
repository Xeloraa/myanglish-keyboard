# Reproducibility

## What this phase provides

- A versioned example schema (`schema/VERSION` = 1.0.0)
- Validation, split, and metric scripts that use the Python standard library only
- An engine adapter that calls the current `MyanglishEngine.suggest` API without changing ranking
- A hard gate: official baseline evaluation does not run without human data

## How to run tooling

From the repository root, with Python 3:

```
python research/tests/run_tests.py
python research/scripts/validate_examples.py research/data/test_only/examples.jsonl
python research/scripts/split_dataset.py --input research/data/test_only/examples.jsonl --out-dir research/output/splits_fixture --seed 13
python research/scripts/evaluate.py --gold research/data/test_only/examples.jsonl --pred <predictions.jsonl>
python research/scripts/evaluate_engine_baseline.py
```

`evaluate_engine_baseline.py` prints `NO DATASET AVAILABLE — evaluation not run.` while `data/human/` has no JSONL examples.

To score the current engine against a file that is **not** the official set (plumbing only):

```
python research/scripts/evaluate_engine_baseline.py --allow-origin test_only --input research/data/test_only/examples.jsonl
```

That invocation is not a benchmark result.

## Engine adapter

Gradle module `:research-adapter` (directory `research/engine-adapter`) depends on `:engine` and does not modify it.

```
.\gradlew.bat :research-adapter:run --args="input.tsv output.jsonl"
```

Input TSV columns: `id`, `myanglish`. Output is prediction JSONL.

## Seeds and versions

Split scripts take `--seed`. Record seed, schema version, git commit, and grouping flags in the split manifest. Paper experiments (Phase E) should pin those values.

## Dependencies

- Research Python: standard library only
- Adapter: existing Kotlin/JVM toolchain already used by `:engine`

## Collection (Phase B)

```
python research/collection/server.py
python research/scripts/collection_dashboard.py
python research/scripts/validate_collection.py --store <store.jsonl>
python research/scripts/ingest_raw.py --source <production.jsonl> --dest research/data/human/raw/ingested.jsonl
python research/scripts/export_collection.py --store <store.jsonl> --kind raw --out <out.jsonl>
python research/scripts/compute_agreement.py
python research/scripts/release_sanitize.py --gold <annotated.jsonl> --out research/data/human/release/public.jsonl
```

Default collection mode is `development`. Empty stores print `NO HUMAN DATA WAS COLLECTED.` Agreement without files prints `NO AGREEMENT DATA AVAILABLE`.

Versions to record later: collection schema 1.0.0, annotation schema 1.0.0, example schema 1.0.0, task bank file hash, `minimum_participant_age`, split `--seed`.

## Phase C commands

```
python research/scripts/research_report.py
python research/scripts/reproduce_dataset.py --version 0.1.0
python research/scripts/sample_second_annotation.py --primary <overlay.jsonl> --out <blind.jsonl> --seed 13
python research/scripts/compute_agreement.py
python research/scripts/detect_disagreement.py --primary a.jsonl --secondary b.jsonl --out d.jsonl
python research/scripts/qc_dataset.py --store <raw.jsonl>
python research/scripts/leakage_report.py --input <human.jsonl> --kind unseen_word --seed 13
python research/scripts/freeze_dataset.py --input <gold.jsonl> --version 0.1.0
python research/scripts/evaluate_gold_baseline.py
```

Empty inputs print `NO HUMAN DATA AVAILABLE` or `NO AGREEMENT DATA AVAILABLE`.

`reproduce_dataset.py` can replay splits, hashes, and scripts from a frozen folder. It cannot replay human judgments.

See also `docs/EXPERIMENT_REPRODUCIBILITY.md` and `scripts/reproduce_experiment.py`.

## What is not reproducible yet

- Actual participant responses (none exist)
- Inter-annotator agreement on real data
- Official train/dev/test files (Phase D)
- Published baseline tables (Phase E)
