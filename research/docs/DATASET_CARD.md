# MyanglishNorm dataset card

Status: infrastructure **IMPLEMENTED**. Human statistics: **[NOT YET AVAILABLE]**.

Do not treat placeholders as collected facts.

## Motivation

[NOT YET AVAILABLE] — We are investigating natural Myanglish → Burmese Unicode normalization. See `COLLECTION_METHODOLOGY.md`.

## Task definition

Input: naturally typed Latin-script Myanglish.  
Output: one or more valid Burmese Unicode references.

## Language

Burmese (Myanmar script) and Latin-script Myanglish. Code-switching may occur.

## Population

[NOT YET AVAILABLE] — intended: consenting Burmese speakers who use Myanglish. None recruited yet.

## Collection procedure

**IMPLEMENTED** (Phase B). Engine-free prompted and free tasks. **REQUIRES HUMAN ACTION** to run.

## Annotation procedure

**IMPLEMENTED** (Phase C overlays, double annotation, adjudication, QC). **[NOT YET AVAILABLE]** as applied to real rows.

## Participant recruitment

**REQUIRES HUMAN ACTION.** [NOT YET AVAILABLE]

## Demographics

Only if ethically collected and necessary. Fields are optional and coarse. **[NOT YET AVAILABLE]**

## Consent

Separate participation, research use, public release, and publication-example permissions. See `ETHICS.md`.

## Exclusion criteria

**IMPLEMENTED** in QC: non-human origin, development rows, fixtures, missing consent, PII FAIL, rejected pipeline status, empty text.

## Annotation guidelines

`guidelines/ANNOTATION.md` and `ANNOTATION_WORKFLOW.md`.

## Disagreement resolution

Adjudication overlay. Multi-reference is not the same as annotator conflict.

## Dataset statistics

[NOT YET AVAILABLE]

Phase D quality script: `scripts/dataset_quality.py` (prints `NO HUMAN DATA AVAILABLE` today).

Human examples: 0  
Gold examples: 0  
Participants: 0

## Known biases

[NOT YET AVAILABLE] — prompted elicitation may be more careful than chat. Task bank is researcher-authored.

## Limitations

No speaker data yet. Literature review incomplete. WER is weak for unsegmented Burmese.

## Licensing

[NOT YET AVAILABLE] for a public dump. Infrastructure is project-authored.

## Intended use

Research on Myanglish normalization and leakage-aware evaluation.

## Prohibited / misleading uses

Do not present fixtures as speaker data. Do not claim official benchmark scores before a frozen human set. Do not identify participants.

## Privacy

No PII by design. Release sanitizer fails closed. **REQUIRES HUMAN ACTION** to review free text before any public dump.

## Maintenance

[NOT YET AVAILABLE]

## Contact

`[RESEARCHER NAME]` · `[RESEARCH EMAIL]` · `[INSTITUTION / INDEPENDENT RESEARCHER]`

## Version history

| Version | Status |
|---------|--------|
| none | No frozen human dataset |
