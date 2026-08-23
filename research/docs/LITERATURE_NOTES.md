# Literature notes

This is **not** a completed systematic review. Verify title, year, venue, and DOI before citing. Do not invent citations.

Initial search **did** find related public resources. Do **not** claim this project is the first Myanglish dataset or system.

## How to read a row

`relevance` is a working note. `difference` is why this project is not a copy of that work.

---

### Burmese NLP / romanization

| Field | Value |
|-------|--------|
| paper | A Neural Network Approach to Romanizing Myanmar Names (working citation; verify) |
| authors | Ding, Chenchen; Utiyama, Masao; Sumita, Eiichiro |
| year | 2017 |
| venue | verify (often cited as name-romanization, not chat Myanglish) |
| URL/DOI | verify before citing |
| dataset | Myanmar names |
| license | not imported |
| method | neural name romanization |
| result | [NOT COPIED] |
| relevance | Formal/name romanization ≠ naturally typed Myanglish |
| difference | We target speaker-typed chat spellings and multi-reference normalization |

| Field | Value |
|-------|--------|
| paper | SEACrowd: A Multilingual Multimodal Data Hub and Benchmark Suite for Southeast Asian Languages |
| authors | Lovenia, Holy; et al. |
| year | 2024 |
| venue | ACL Findings (verify page) |
| URL/DOI | https://aclanthology.org/2024.findings-acl.393/ (verify) |
| dataset | many SEA datasets including `burmese_romanize` listings |
| license | per constituent dataset |
| method | hub / benchmark suite |
| result | [NOT COPIED] |
| relevance | Catalogues Burmese romanization resources |
| difference | We do not import those rows as `origin=human` |

| Field | Value |
|-------|--------|
| paper | MLC / official Burmese romanization schemes (standard, not a single ACL paper) |
| authors | Myanmar Language Commission and later descriptions |
| year | various |
| venue | standards / textbooks |
| URL/DOI | verify the specific edition |
| dataset | n/a |
| license | standard text |
| method | deterministic romanization |
| result | n/a |
| relevance | Contrast condition for synthetic/deterministic Latin |
| difference | Natural Myanglish is not MLC |

| Field | Value |
|-------|--------|
| paper | Hugging Face dataset card: DatarrX/myX-myanmar-to-myanglish-corpus |
| authors | dataset authors on the hub (verify) |
| year | listed on hub |
| venue | dataset, not a peer-reviewed benchmark paper |
| URL/DOI | https://huggingface.co/datasets/DatarrX/myX-myanmar-to-myanglish-corpus |
| dataset | paired Myanmar / Myanglish |
| license | read the hub card before any use |
| method | corpus |
| result | n/a |
| relevance | Existing paired resource |
| difference | Not imported; would be `origin=external` only after license review |

### Lexical normalization

| Field | Value |
|-------|--------|
| paper | Multi-LexNorm Shared Task: Multilingual Lexical Normalization |
| authors | van der Goot, Rob; et al. |
| year | 2021 |
| venue | W-NUT 2021 |
| URL/DOI | https://aclanthology.org/2021.wnut-1.55/ |
| dataset | MultiLexNorm |
| license | see shared-task materials |
| method | shared task; several systems |
| result | reported in the overview paper — do not copy numbers here as ours |
| relevance | Closest shared-task framing (social-text normalization, many languages) |
| difference | Burmese/Myanglish is not a MultiLexNorm language; our gold is multi-reference normalization to Unicode Burmese |

| Field | Value |
|-------|--------|
| paper | MultiLexNorm++ / later multilingual lexical-normalization shared tasks |
| authors | verify the specific edition before citing |
| year | verify |
| venue | verify |
| URL/DOI | verify |
| dataset | successor lexnorm sets |
| license | verify |
| method | shared task |
| result | [NOT COPIED] |
| relevance | Same family as MultiLexNorm |
| difference | Still not a Myanglish speaker-collected benchmark |

| Field | Value |
|-------|--------|
| paper | Shared Task on Twitter Lexical Normalization |
| authors | Baldwin, Timothy; et al. |
| year | 2015 |
| venue | W-NUT / ACL workshop (verify) |
| URL/DOI | https://aclanthology.org/W15-4300/ (verify the exact workshop intro) |
| dataset | English Twitter lexnorm |
| license | shared-task |
| method | shared task |
| result | [NOT COPIED] |
| relevance | Early lexnorm evaluation design |
| difference | English Twitter, not Burmese |

### Roman-Urdu / Sinhala romanization

| Field | Value |
|-------|--------|
| paper | Lexical normalization / Roman-Urdu NLP surveys and datasets (several papers) |
| authors | e.g. Sharf, Zareen; Rahman, Saif ur; and later Roman-Urdu work — verify the specific paper you cite |
| year | 2017 onward |
| venue | verify |
| URL/DOI | verify |
| dataset | Roman-Urdu |
| license | per paper |
| method | classification / normalization |
| result | [NOT COPIED] |
| relevance | Another natural romanized-language setting |
| difference | Different language; we do not reuse those labels |

| Field | Value |
|-------|--------|
| paper | Survey on Publicly Available Sinhala Natural Language Processing Resources |
| authors | de Silva, Nisansa |
| year | 2019 (arXiv / later updates — verify version) |
| venue | arXiv |
| URL/DOI | https://arxiv.org/abs/1906.02358 |
| dataset | survey |
| license | n/a |
| method | survey |
| result | n/a |
| relevance | Sinhala romanization / resource landscape |
| difference | Survey, not a Myanglish benchmark |

### Multilingual tokenization / low-resource NLP

| Field | Value |
|-------|--------|
| paper | Tokenization and fertility analyses in multilingual LM papers (e.g. work discussing non-Latin scripts) |
| authors | cite a specific measured paper; do not invent one |
| year | verify |
| venue | verify |
| URL/DOI | verify |
| dataset | n/a |
| license | n/a |
| method | tokenizer analysis |
| result | [NOT YET MEASURED HERE] |
| relevance | Optional tokenization experiment |
| difference | We do not claim Myanglish reduces LLM cost without measurements |

### Burmese ASR / text normalization

| Field | Value |
|-------|--------|
| paper | Burmese ASR and related text-normalization papers (several; e.g. work by Win Pa Pa and collaborators) |
| authors | verify the specific paper |
| year | verify |
| venue | verify |
| URL/DOI | verify |
| dataset | speech / written Burmese |
| license | per corpus |
| method | ASR / TN |
| result | [NOT COPIED] |
| relevance | Written TN is adjacent but not Latin-Myanglish → Unicode |
| difference | Speech TN ≠ Myanglish keyboard input |

## Import policy

Do not vendor external corpora in this phase. Later use: `origin=external`, keep the license, never relabel as project-collected `human`.
