# Data statement (MyanglishNorm)

This statement exists so a later paper can cite how data were (or were not) created. It is not a claim that speaker data exist.

**Human examples: 0. NO HUMAN DATA AVAILABLE.**

## Curation rationale

We are building a normalization benchmark for naturally occurring Myanglish. The keyboard is an instrument, not the dataset.

## Language variety

Target: everyday Burmese written in Latin letters by Myanmar speakers, plus Burmese Unicode references. Formal romanization is labeled separately and is not the object of study.

## Speaker demographic

[NOT YET AVAILABLE]. Collection metadata, if used later, is optional and coarse (age range, broad region). Exact age and city are not collected.

## Annotator demographic

[NOT YET AVAILABLE]. Annotator ids are pseudonyms (`ann_…`).

## Speech / text situation

Designed elicitation: prompted Burmese targets and free chat scenarios. Not scraped social media. Not keyboard logs.

## Text characteristics

Expected later: spelling variation, spacing, abbreviations, code-switching, ambiguity. None observed yet because no participants have typed.

## Recording / collection quality

App is local, engine-free, explicit submit only. Development mode writes `origin=test_only`.

## Provenance classes (do not mix)

| Class | Meaning | Present now |
|-------|---------|-------------|
| Human-collected | Consented speaker submissions | No |
| Project-authored fixtures | `data/test_only/` | Yes (tooling only) |
| External resources | Third-party corpora | Not imported |
| Synthetic | Rule/model Latinizations | Empty |
| Generated | Internal machine output | Empty |

## Annotation

Overlays only. Raw rows are immutable. Double annotation default 10%, seeded. Gold requires a legal pipeline transition.

Official test eligibility is documented in `guidelines/SPLIT_ELIGIBILITY.md`. Production collection will not start until ethics/contact fields are explicit.

## Confidentiality

PII scanner: PASS / FLAG / FAIL. Release excludes rows without public-release consent.

## Limitations and ethical notes

Researcher must determine ethics requirements before launch. Default minimum age 18. This file is not a legal determination.
