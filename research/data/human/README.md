# Human-collected examples

Official benchmark JSONL (`*.jsonl` in this folder, not in subfolders) is still **empty**.

Pipeline folders:

| Path | Role |
|------|------|
| `raw/` | Immutable consented submissions |
| `annotated/` | Annotation overlays |
| `adjudicated/` | Disagreement resolutions |
| `gold/` | Post-QC gold candidates (not official eval) |
| `frozen/` | Immutable hashed versions |
| `release/` | Sanitized public-export candidates |

`NO HUMAN DATA WAS COLLECTED.`

Do not place synthetic, generated, external, or test fixtures here.

The collection app writes to `research/collection/var/<mode>/`, not directly into this folder.
