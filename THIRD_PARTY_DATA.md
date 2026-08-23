# Third-party linguistic data

Date accessed: 2026-08-23

This file records every Burmese/Myanmar lexical resource investigated for
engine expansion. **Project-authored rows (~2,146) are unchanged.**

The Android app stays offline. No dictionary is fetched at runtime.

---

## Accepted

### Myanmar Open Wordnet (MOW) 0.1.3

| Field | Value |
|-------|--------|
| Name | Myanmar Open Wordnet (MOW) |
| URL | https://github.com/myanmaropenwordnet/mow |
| Site | https://wordnet.burmese.sg/ |
| Maintainer | Computational Linguistics Lab, Nanyang Technological University (Wenjie Wang, Francis Bond) |
| Exact license | **Creative Commons Attribution 4.0 International (CC BY 4.0)** — `engine/third_party/mow/License.md` |
| Commercial redistribution | Yes (CC BY 4.0) |
| Modification | Yes |
| Redistribution | Yes |
| Attribution | Required (creator, license notice, link, mark modifications) |
| Entries in source | 1,476 tab rows; ~1,041 unique Burmese lemmas; 1,198 synsets |
| Format | `synset-id  mya:lemma  <Burmese>` |
| Burmese-script coverage | Yes (lemmas) |
| English/romanization in 0.1.3 tab | No. OMW 0.1.2 browse UI advertised MLCTS search; that romanization is **not** in this tab file. |
| Suitable for offline keyboard | Only as a **lemma list**. It is a wordnet, not a Myanglish dictionary. |
| Bundling in this MIT project | Yes, with attribution. Derived rows stay a separate layer. CC BY 4.0 does not require share-alike. |
| Uncertainty | The project website says “so long as the resulting product is under the same license” while also labeling **CC BY 4.0**. GitHub `License.md` is the standard CC BY 4.0 text (no ShareAlike). We follow the **license file**, and keep MOW data / derived tables attributed and separable. |

**What we imported**

- Vendored original files under `engine/third_party/mow/` (tab + License.md + README.md).
- Runtime rows: `engine/src/main/kotlin/.../data/mow/MowMappings.kt`.
- Only lemmas that (1) are not already in the project table, (2) can be spelled by concatenating **existing project Myanmar pieces**, (3) survived English/short-token filters, and (4) passed a false-compound review.
- We did **not** invent romanizations for the other ~1,000 lemmas.
- We did **not** copy `mya2rom`.

**Citation (as requested by MOW)**

Wenjie Wang and Francis Bond (in-progress), *An Introduction to Myanmar Open Wordnet*, Linguistic Issues in Language Technology.

---

## Rejected (not imported)

### mya2rom (MOW romanizer)

| Field | Value |
|-------|--------|
| URL | https://github.com/myanmaropenwordnet/mya2rom |
| License | **CC BY-SA 4.0** (GitHub SPDX) |
| Why rejected | ShareAlike. Copying its tables/code into this MIT app would impose SA on that derived layer. Formal MLCTS ≠ user Myanglish. |

A **project-authored** prototype lives at `engine/scripts/myanglish_romanize.py`. On the current hand-curated table it exact-matches only ~5% of canonical spellings, so it is **not** used to generate production rows.

### MyOrdbok / laisiangtho/dictionary

| Field | Value |
|-------|--------|
| URLs | https://github.com/laisiangtho/dictionary , https://github.com/khensolomon/myordbok , https://myordbok.com |
| Repo license | MIT (Flutter/web **software**) |
| Why rejected | MIT on the app does **not** license the lexical database. Site ToS: content owned/licensed by MyOrdbok; service described as personal/non-commercial. Grammar material cited from copyrighted *မြန်မာသဒ္ဒါ* volumes. Provenance of `word.db` / definitions is unclear. |

### burmesedict.txt (ICU / Myanmar Karen Word Lists)

| Field | Value |
|-------|--------|
| URL | ICU `brkitr/burmesedict.txt`; origin github.com/kanyawtech/myanmar-karen-word-lists (repo not reachable 2026-08-23) |
| License | BSD-style (© 2013 LeRoy Benjamin Sharon; © 2014 IBM and others) |
| Commercial / modify / redistribute | Yes, with notice + no endorsement using the project name |
| Why not imported | Legal enough to bundle, but it is a **word-break list** (~40k Burmese strings), not Myanglish. Auto-romanizing it would invent thousands of keys. |

### kanaung/wordlists

| Field | Value |
|-------|--------|
| URL | https://github.com/kanaung/wordlists |
| Repo license | WTFPL |
| Why rejected | README states the words were taken from the 2003 official *မြန်မာစာလုံးပေါင်းသတ်ပုံကျမ်း* (Myanmar Department of Education). A repo license does not clear a government publication’s copyright. |

### myanmartools/myanmar-words

| Field | Value |
|-------|--------|
| URL | https://github.com/myanmartools/myanmar-words |
| License | MIT (explicitly on the data, © Myanmar Linguistics team) |
| Why not imported this phase | Permissive, but Burmese-only (~27k POS-tagged words), no romanization. Same “do not invent thousands of keys” rule. Residual uncertainty: compilation method is not fully documented. Revisit after a proven romanizer. |

### burmese-lexicon/burmese-lexicon

| Field | Value |
|-------|--------|
| URL | https://github.com/burmese-lexicon/burmese-lexicon |
| License | Unlicense **on the app repo** |
| Why rejected | Crowd-sourced site/app. Contributor copyright in definitions is not clearly dedicated. Not treated as a redistributable lexicon. |

### Other / not used

- Princeton WordNet synset IDs appear in MOW rows; we store the Burmese lemma + synset id in the note, not PWN gloss text.
- No copyrighted dictionary websites were scraped.

---

## How derived rows are marked

`RomanMapping.source`:

- `project` — hand-curated Phase 3 / 5B / 6 / 6B
- `mow` — composed from MOW 0.1.3 lemmas

Imported rows also use `MappingConfidence.NORMAL` (existing rank input). The rank **formula** is unchanged.
