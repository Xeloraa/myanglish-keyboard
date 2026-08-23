# Experiment reproducibility

**IMPLEMENTED** as recording + scripts. Empirical runs: **NOT RUN**.

An experiment is identified by:

`dataset content hash + config hash + code version (git commit)`

## Recorded fields

| Field | Source |
|-------|--------|
| git commit | `git rev-parse HEAD` or `unavailable` |
| dataset version / SHA-256 | freeze manifest |
| configuration hash | SHA-256 of sorted JSON |
| schema version | 1.0.0 |
| Python version | `sys.version` |
| JVM version | `java -version` first line or unavailable |
| OS | `platform.system/release` |
| tokenizer / model | config; default whitespace / current engine |
| random seed | split and sampling seeds |
| timestamp | UTC, for logs only |
| command | argv |

Hardware is recorded as **unavailable** unless a researcher fills it in.

## One-command helpers

```
python research/scripts/research_report.py
python research/scripts/reproduce_dataset.py --version 0.1.0
python research/scripts/reproduce_experiment.py --config research/experiments/synthetic_vs_natural/configs/example.json
python research/scripts/evaluate_engine_baseline.py
```

`reproduce_dataset.py` cannot replay human judgments.

If no frozen human set exists, official evaluation prints:

`NO DATASET AVAILABLE — evaluation not run.`
