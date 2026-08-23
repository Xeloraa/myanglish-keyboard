# Annotation workflow

Participant text is **not** gold.

```
Participant response
        ↓
Raw immutable record          (data/human/raw or collection/var)
        ↓
Primary annotation            (data/human/annotated)
        ↓
Second annotation (default 10% sample)
        ↓
Adjudication if disagreement  (data/human/adjudicated)
        ↓
Gold / reference set
        ↓
Release eligibility check
        ↓
Benchmark split
```

Pipeline states (strict): `unannotated` → `primary_annotated` → (`second_annotated` if sampled) → `disagreement` / `adjudicated` → `gold`. Also `rejected` and `unresolved`.

Gold cannot return to `primary_annotated`.

Primary → gold is allowed only when `sampling_outcome=not_sampled`. Sampled rows must go through a second annotation.

Linguistic decisions stay: `confirmed`, `probable`, `ambiguous`, `unresolved`, `rejected`.

Ambiguity class is separate: `clear`, `multi_reference`, `ambiguous`, `unresolved`. Multiple valid references are not the same as annotator disagreement.

Do not change a raw file. Write overlays.

Researcher UI: `annotation/index.html` (local file, no engine).

Agreement script: `scripts/compute_agreement.py`. With no annotation files it prints:

`NO AGREEMENT DATA AVAILABLE`

Cohen's kappa is not the default: the label space is open and multi-reference. Exact-set agreement and Jaccard are implemented instead.

Eligibility for train / official test / diagnostic: `SPLIT_ELIGIBILITY.md`.

This workflow is **ready**. No annotations have been performed.
