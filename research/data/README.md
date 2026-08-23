# Research data classes

Every example file must belong to **exactly one** origin. Do not mix origins in the same JSONL file. Do not copy a file from one class into another without changing `origin` and documenting the move.

| Directory | `origin` value | Meaning |
|-----------|----------------|---------|
| `human/` | `human` | Manually collected from consenting Burmese speakers, then annotated. **This is the only official evaluation set.** |
| `synthetic/` | `synthetic` | Rule-based or model-generated Myanglish created for experiments. Never report as speaker data. |
| `external/` | `external` | Third-party corpora used only after license review. Never re-label as ours. |
| `generated/` | `generated` | Project-internal generated rows (for example romanizer output). Not human. |
| `test_only/` | `test_only` | Tiny fixtures for tooling tests. Not a benchmark. Not speaker-collected. |

`data/human/` now has `raw/`, `annotated/`, `adjudicated/`, and `release/` subfolders. Official baseline evaluation still looks only at **top-level** `human/*.jsonl` (none exist) and must print:

`NO DATASET AVAILABLE — evaluation not run.`

when that directory has no example files.

## File naming

Use versioned JSONL:

```
<origin>_<collection>_<YYYYMMDD>.jsonl
```

Example (after real collection exists): `human_session01_20260823.jsonl`

TSV export is allowed if it contains the same columns as the schema. Prefer JSONL as the canonical form.
