# Split design

Random row-level shuffling is **not** enough for MyanglishNorm.

## Why random splits leak

Myanglish is many-to-many:

- One Burmese word has many Latin spellings (`mingalarpar` / `mingala par`).
- One Latin string can map to several Burmese readings.
- One speaker or annotator has a stable spelling style.
- Phrase rows share stems with word rows.

A random 80/10/10 split can put `mingalarpar` in train and `mingala par` in test. That looks like generalization while actually testing the same lemma. It can also put the same annotator’s habits on both sides.

## Required split families

Scripts in `scripts/split_dataset.py` build three complementary views. Each view still has train / dev / test files.

### 1. Seen-word / seen-spelling

The pair `(lemma_id, normalized_myanglish)` appears in train. Test items reuse **both** the lemma and that exact spelling (for example, a later collection of the same typing). This measures in-vocabulary memorization, not generalization.

### 2. Seen-word / unseen-spelling

The `lemma_id` appears in train, but the test spelling does not. This measures spelling variation for known words.

### 3. Unseen-word

The `lemma_id` does not appear in train or dev. This measures word-level generalization / OOV behavior.

## Leakage grouping

The splitter can also **block** groups so that all rows with the same key stay on one side:

| `--group-by` | Key | Why |
|--------------|-----|-----|
| `lemma` | `lemma_id` (else primary Burmese) | Prevents word leakage |
| `annotator` | `annotator_id` | Prevents annotator-style leakage |
| `source` | `source` | Prevents collection-channel leakage |
| `collection` | `collection_id` | Prevents session leakage |
| `speaker` | `speaker_id` | Prevents speaker-style leakage |
| `participant` | `participant_id` (else speaker) | Prevents the same person appearing in train and test |
| `session` | `session_id` (else collection) | Prevents one sitting leaking across splits |

Participant leakage inflates results: one person reuses spacing, vowels, and abbreviations. A random split can put their `mingalarpar` in train and their `mingala par` in test and call that generalization.

Use grouping for the official unseen-word split. Document the grouping in the output manifest.

## Procedure

1. Validate JSONL (`scripts/validate_examples.py`).
2. Decide the evaluation subset (`origin=human`, drop `uncertain` if required).
3. Run `scripts/split_dataset.py` with a fixed `--seed`.
4. Write a manifest JSON that records seed, grouping, and counts.
5. Never tune on test.

Until `data/human/` has examples, split scripts should be exercised only on `data/test_only/`.

Phase C adds `scripts/leakage_report.py` for participant, session, source, exact/normalized Myanglish, and Burmese-reference flags. Items can be labeled `SEEN_WORD`, `UNSEEN_SPELLING`, or `UNSEEN_WORD`. Flags are reports, not deletions. The official leakage script refuses non-human files.

Phase D: `scripts/official_splits.py` builds participant-blocked train/dev/test and writes `leakage.json`. Eligibility: `guidelines/SPLIT_ELIGIBILITY.md`. Official test excludes AMBIGUOUS and UNRESOLVED. MULTI_REFERENCE remains eligible.
