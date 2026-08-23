# MyanglishNorm annotation guidelines

Version 1.0.0. These rules are for human annotators. They are not a claim that one romanization is official.

Do not record legal names, phone numbers, emails, handles, or other personal identifying information. Use opaque `annotator_id` and `speaker_id` tokens.

## Task

Given a Latin-script string that a Myanmar speaker typed or wrote, record:

1. The string as written (`myanglish`)
2. One or more acceptable Burmese Unicode readings (`references`)
3. Metadata that later evaluation and splits will need

If the string is not Myanglish, say so with `script_class` instead of forcing a Burmese output.

## What counts as Myanglish

**Natural Myanglish** (`script_class=natural_myanglish`) is Latin-letter text that a Myanmar speaker uses to write Burmese words as they sound or as they usually type them.

Typical properties:

- Latin letters represent Burmese syllables (`mingalarpar`, `khinbyar`, `thwa`)
- Spelling varies by speaker, chat habit, and dialect
- Spacing may follow English habits, syllable habits, or no spaces
- The intended language of the token is Burmese, even if some letters look like English words

Include informal chat shortenings when the annotator can defend a Burmese reading (`tl` for `တယ်` is allowed if the context supports it).

## What does not count

Do **not** label the following as natural Myanglish:

| Class | `script_class` | Include as a normalization item? |
|-------|----------------|----------------------------------|
| Formal / standard romanization (MLC, ALA-LC, scholarly IPA-like Latin) | `formal_romanization` | Only if the study explicitly wants that contrast. Mark it. Do not treat it as everyday typing. |
| Pure English | `pure_english` | No Burmese reference required. Leave `references` with a note, or exclude from the normalization subset. |
| Burmese Unicode already | `burmese_unicode` | Not a Latin-normalization item. |
| Mixed Burmese–English | `mixed` | Yes, but mark `is_code_switched=true` and keep English spans in Latin. |

If you are unsure, set `confidence=uncertain` and `is_uncertain=true`. Do not invent a reading.

## Five-way text distinction

Annotators must choose exactly one `script_class`:

1. **Natural Myanglish** — everyday Latin-script Burmese.
2. **Formal / standard romanization** — library or academic Latinization, not chat spelling.
3. **Pure English** — the token is English and is not standing in for a Burmese word.
4. **Burmese Unicode** — Myanmar script is already present as the main text.
5. **Mixed Burmese–English** — one utterance contains both English words and Myanglish or Burmese.

A sentence can be mixed even if one token inside it is natural Myanglish. Classify the **example span** you are storing, not an idealized word.

## Burmese Unicode

- Use Unicode Myanmar script, NFC if your editor can apply it.
- Do not store Zawgyi-encoded text. If the source is Zawgyi, convert with a checked converter and note the conversion in `notes`.
- Do not add honorific particles the speaker did not imply.
- Do not “correct” the speaker into a more formal Burmese register unless the task is explicitly register-normalized. Default: intended everyday Burmese.

## Spaces

- Keep the speaker’s Latin spacing in `myanglish`.
- Burmese references normally omit English-style spaces between syllables unless the speaker clearly intended a phrase boundary that Burmese writers would also space (rare).
- `is_multiword=true` when the example is a phrase (`mingalarpar` → `မင်္ဂလာပါ` counts as multiword / multi-syllable phrase).
- Do not insert spaces into `myanglish` to make it “prettier.”

## Punctuation

- Strip surrounding decorative punctuation from the evaluation span when it is not part of the word (`mingalarpar!!!` → store `mingalarpar` and mention the bangs in `notes` or `context`).
- Keep punctuation that is linguistic (`?` after a question) in `context`, not inside `myanglish`, unless the study later adds a punctuation track.
- Emoji belong in `context`, never in `myanglish` or `references`.

## English / Burmese code-switching

- Set `is_code_switched=true` and `script_class=mixed`.
- Normalize only the Myanglish / Burmese spans.
- Leave English words in Latin in the reference if they were English (`order mohinga` → `order မုန့်ဟင်းခါး` is acceptable when `order` is English).
- If an English-looking token is actually Myanglish for a Burmese word (`computer` used for `ကွန်ပျူတာ`), treat it as Myanglish, not code-switching, and record the Burmese.

## Names

- Set `is_name=true`.
- Use a well-known public form if the name is a public figure or place.
- For private individuals, do **not** store the real name. Skip the example or replace it with a consented initialism that cannot identify the person.
- Multiple Latin spellings of the same name are allowed as separate rows sharing one `lemma_id`.

## Ambiguous spellings

Short Myanglish strings are often many-to-many (`sa` could be `စား` or `စာ`).

- Set `is_ambiguous=true`.
- Record every reading you can defend from the context.
- If context is missing, keep multiple references and set `confidence` to `medium`, `low`, or `uncertain`.
- Do not pick a single winner just to make evaluation easier.

## Multiple valid Burmese outputs

Use `references` (array), not a single forced string.

- Mark one `is_primary=true` when a reading is clearly intended.
- If no primary exists, leave all `is_primary=false` and set `is_ambiguous=true`.
- Evaluation uses **any-reference** exact match unless a script is told to use the primary only.

Multiple Myanglish spellings of one Burmese target must be **separate rows** that share `lemma_id`. `alternate_myanglish` is a convenience index, not a substitute for those rows.

## Uncertain annotations

When the annotator cannot defend a reading:

1. Set `confidence=uncertain` and `is_uncertain=true`.
2. Explain the doubt in `notes`.
3. Prefer omitting the example from the scored test set later rather than guessing.

Low-confidence rows may still be kept for analysis. Split scripts can exclude `uncertain` when building a scored benchmark.

## Unknown / OOV

- Do not require the current keyboard lexicon to contain the word.
- Leave `is_oov` null unless you are tagging against a **frozen, dated** lexicon snapshot.
- Evaluation computes OOV as “system returned no candidates” unless a snapshot flag is present.

## Source and annotator fields

| Field | Rule |
|-------|------|
| `origin` | `human` for speaker data. Never relabel synthetic as human. |
| `source` | Fine-grained provenance (`speaker_session`, `consented_keyboard_log`). |
| `annotator_id` | Pseudonym only. |
| `speaker_id` | Pseudonym only. Optional. |
| `collection_id` | Session or batch, used to block leakage. |

## Quick reject list

Reject or recode an example when:

- It contains PII
- It is copied from a copyrighted list and presented as speaker data
- It is generated by a model and `origin` was set to `human`
- The Latin is a formal romanization but labeled natural Myanglish
- The Burmese side is Zawgyi or mojibake
