# Engine (`:engine`)

Pure Kotlin/JVM language module. No Android types, no networking.

> This is an experimental/development transliteration engine and does not claim to represent an official Burmese romanization standard.

This remains a **development lexicon and is not a complete Burmese dictionary**. It should eventually be replaced or expanded with properly sourced and licensed linguistic data.

## Current architecture

```
typed input
    → Normalizer (trim, collapse space, Locale.ROOT lowercase)
    → safety checks (Myanmar / punctuation / empty)
    → exact whole-word lookup (FixtureDictionary)
    → bounded syllable/token search (all complete paths, capped)
    → romanization alternatives (canonical + documented variants)
    → assemble Myanmar
    → merge same text / rank
    → List<Candidate>
```

Public API:

- `Normalizer.normalize(input)`
- `SuggestionEngine.suggest(input, maxCandidates = 5)`
- `MyanglishEngine`
- `Candidate(text, score)`

Linguistic rows live under `engine/.../engine/data/` and can be extended without changing `suggest`.

## Vocabulary (Phase 6 / 6B)

About **2,172 mapping rows** (2,146 project-authored + 26 MOW-derived compounds):

| Layer | Approx. rows |
|-------|----------------|
| Phase 3 core | 26 |
| Phase 5B everyday table | 96 |
| Phase 6 + 6B table (batches A–F) | 2,024 |
| MOW 0.1.3 derived layer (CC BY 4.0) | 26 |
| **Total** | **~2,172** |

Of the Phase 6/6B rows, about **75** are documented variants and about **270** are stored phrases. The rest are canonical words.

This is still not a comprehensive dictionary. Quality was preferred over padding. Phase 6B stopped when leftover ideas were mostly ambiguous, English-colliding, or redundant.

### Categories

| Category | Examples |
|----------|----------|
| greeting | `mingalarpar`, `hotepar`, `hotekenaw` |
| pronoun | `kyundaw`, `kyunma`, `koy`, `chitthu` |
| family | `ako`, `ama`, `thamee`, `phayphay` |
| question | `bathu`, `behaachin`, `nalele` |
| verb | `phat`, `chet`, `pite`, `narkaung` |
| adjective | `athit`, `hlapa`, `thantshin` |
| noun | `khwe`, `kyong`, `lett`, `takaa` |
| food | `mohinga`, `sarthauksine`, `thayet` |
| drink | `kawfi`, `laphetyay`, `yaythit` |
| school | `thincha`, `takkatho`, `ingaleik` |
| work | `yone`, `lasar`, `asiway` |
| tech | `computer`, `laaptop`, `wifi` |
| travel | `teksi`, `layhseik`, `lanlyauk` |
| place | `naypyitaw`, `pagan`, `htwetpauk` |
| shopping | `kyap`, `zaynhoon`, `ngwe` |
| time | `sanay`, `hnitthitku`, `khananay` |
| number | `seh`, `titra`, `thunja` |
| weather | `moeywa`, `montine`, `ayeemi` |
| emotion | `yotha`, `kyosar`, `seikpyet` |
| health | `khoungmu`, `aphya`, `hsayyone` |
| particle | `toae`, `khay`, `loe` |
| chat | `grusite`, `okay`, `twemal` |
| phrase | `saryin`, `thwakhay`, `grusitepar` |
| color | `ahni`, `ahpyu`, `shweyaung` |
| animal | `sone`, `kyaah`, `myauk` |
| plant | `ahpin`, `wah`, `thitywat` |
| body | `sonpin`, `chyetaung`, `hnalone` |
| clothing | `tishut`, `baungbee`, `wutson` |
| household | `yaykhethada`, `eakon`, `tadarr` |
| job | `dokta`, `yee`, `thunapyu` |
| finance | `bhan`, `ngwetin`, `amyatt` |
| social | `oupswe`, `pheitbuk`, `watsap` |
| game | `geim`, `fonegeim` |
| sport | `baullone`, `chinlone`, `yaykuu` |
| music | `thachinn`, `hsaingwaing` |
| hobby | `yokehsin`, `tivi`, `pankyi` |
| culture | `thingyan`, `inle`, `shwedagon` |
| country | `gyapan`, `tayoke`, `sinkapu` |
| fruit | `nanat`, `durin`, `peinne` |
| vegetable | `gawhpi`, `ngaroke`, `hmo` |
| adverb | `ahmyan`, `ahkone`, `tawtaw` |
| religion | `phongyi`, `ahlu`, `tayahtain` |
| emergency | `ayaypau`, `antaray`, `thukhoe` |

## How mappings are represented

Rows are data (`RomanMapping`), not `if (input == …)` / `when` chains.

| Field | Role |
|-------|------|
| `pattern` | normalized Latin token the segmenter can consume |
| `myanmar` | Unicode piece or whole word |
| `kind` | `CANONICAL` or `VARIANT` |
| `canonicalName` | the stronger spelling a variant belongs to |
| `standalone` | whether one piece is enough to emit a candidate |
| `confidence` | `HIGH` or weaker `NORMAL` (rank input only) |
| `note` | why the row exists, including the reason for each alias |
| `category` | grouping for docs/tests; not a rank signal |
| `source` | `project` (hand-authored) or `mow` (MOW-derived); not a rank signal |

Phase 3 core lives in `DevelopmentMappings`. Phase 5B rows live in `VocabMappings`. Phase 6 rows are compact TSV-style tables in `data/phase6/` parsed by `Phase6Format`. All are concatenated into `DevelopmentMappings.all`.

Authoring TSV lives under `engine/scripts/` and is generated into Kotlin. The Kotlin tables are the runtime source of truth.

Exact compact phrases that should outrank assembly remain in `FixtureDictionary` (still a small high-rank list).

## Variants

Only aliases with a short documented reason are included. Canonical spellings outrank them (0.90 or 1.0 vs 0.80).

Phase 6/6B adds aliases such as `kyundor`/`kyundaw`, `sonee`/`sone`, `grup`/`oupswe`, `gyapann`/`gyapan`, `bagan`/`pagan`, `computor`/`computer`. Older Phase 3/5B aliases (`kyae`, `chey`, `bar`, `tamin`, `kyoung`, …) are unchanged.

Uncertain spellings are omitted. Still omitted: `la`→လာ, `ko`→ကို, free `ma`/`ba`/`beh`, `shit`→ရှစ်, English `way`/`lite`/`tone`/`wut`/`son` as Myanglish tokens. Country English names (`japan`, `china`, `singapore`) stay empty; use `gyapan`, `tayoke`, `sinkapu`.

## Ranking

Scores are **rank keys**, not probabilities:

1. Exact whole-word hit → `1.0`
2. Canonical assembly / standalone → `0.90`
3. Any variant in the path → base `0.80`
4. Minus `0.01` per extra variant after the first
5. Minus `0.005` per syllable beyond two
6. Minus `0.02` per NORMAL-confidence piece (`tl`)
7. Tie-break: Myanmar text order

## Safety / ambiguity

Empty list when input is empty, contains Myanmar, contains punctuation/digits, cannot be fully consumed, or is a lone non-standalone particle.

Short ambiguous tokens are not in the table: `ma`, `ba`, `beh`, `ko`, `la`, and also `ok` (use `okay` / `oke`).

Ordinary English such as `hello`, `this`, `china`, `github`, `google` still yields no Burmese candidate.

Some Latin strings are **intentional Myanglish/loanword spellings**, not English pass-through:

| typed | Myanmar | why |
|-------|---------|-----|
| `phone` | ဖုန်း | already in Phase 5B; people type this in chat |
| `name` | နာမည် | common Myanglish for နာမည် |
| `okay` | အိုကေ | common chat loanword |
| `computer` | ကွန်ပျူတာ | established loanword |
| `internet` | အင်တာနက် | established loanword |
| `online` | အွန်လိုင်း | established loanword |
| `wifi` | ဝိုင်ဖိုင် | established loanword |
| `email` | အီးမေးလ် | established loanword |
| `hotel` | ဟိုတယ် | established loanword |
| `video` | ဗီဒီယို | established loanword |

## Data provenance

The 2,146 Phase 3 / 5B / 6 / 6B rows remain **project-authored**. A separate 26-row layer is derived from Myanmar Open Wordnet 0.1.3 (CC BY 4.0). See [THIRD_PARTY_DATA.md](../THIRD_PARTY_DATA.md). `RomanMapping.source` is `project` or `mow`.

## Performance

The larger table is still an in-memory list scanned longest-first per token (cap 48 characters). About 2,100 rows is still small. Unit tests repeat lookups and expect them to finish well under two seconds. No startup cache or index was added.

## Known gaps

- Not a complete Burmese dictionary
- No grammar / context model, so short tokens stay omitted
- Mixed English/Myanglish is still unsolved
- Some everyday words were skipped because the spelling or Unicode form was uncertain
- Cat is `kyong` (ကြောင်) because `kyaung` is already ကျောင်း
- Currency is `kyap` (ကျပ်) because `kyat` is already ကြက်
- Come/negation use whole phrases (`lapar`, `mathi`) because `la` / `ma` are unsafe

## Tests

```powershell
.\gradlew.bat :engine:test
```
