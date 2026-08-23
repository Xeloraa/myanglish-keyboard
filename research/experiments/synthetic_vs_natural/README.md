# Synthetic vs natural transfer (scaffolding)

**Status:** experiment **IMPLEMENTED** as configuration + contamination gates. **NOT RUN** on real data.

Question: do systems trained or evaluated on deterministic/synthetic romanization transfer to naturally occurring human Myanglish?

## Origin rules

| Label | May enter human official test? |
|-------|--------------------------------|
| NATURAL (`origin=human`) | Yes, after gold + freeze |
| SYNTHETIC (`origin=synthetic`) | No |
| EXTERNAL (`origin=external`) | No |
| GENERATED (`origin=generated`) | No |
| TEST_ONLY (`origin=test_only`) | No |

This experiment must never relabel synthetic rows as human.

Do not generate fake human data here. A later phase may add `origin=synthetic` files under `research/data/synthetic/` only.

## Config fields

See `configs/example.json`: source dataset, romanization method, split, model, seed, metrics, output hash.

## Run

```
python research/experiments/synthetic_vs_natural/scripts/run_experiment.py --config research/experiments/synthetic_vs_natural/configs/example.json
```

With no human gold this prints `NO DATASET AVAILABLE — evaluation not run.`
