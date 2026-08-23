# Ethics, privacy, and licensing

Researcher must determine applicable ethics/consent requirements for their jurisdiction and institution before collecting data. This document is a protocol, not a legal opinion, and is not “legally sufficient” by itself.

## Informed consent

The collection app shows a plain-language sheet and **separate** controls for:

1. Taking part
2. Research use of anonymized answers
3. Public dataset release
4. Optional paper-quote permission (cannot be true if public release is false)

No data is stored until participation and research use are both accepted. See `collection/protocol/`.

## Minors and vulnerable participants

- Config: `minimum_participant_age` (default **18**).
- Participants must attest they meet that minimum.
- Do not assume minors can take part without appropriate consent and approval.
- If the researcher lowers the minimum, they must handle parental/guardian consent and any local review themselves.
- The system does not implement those extra legal workflows.

People who may be at extra risk (for example, political targeting through chat text) should be considered before launch. Free-form text can reveal more than a word list.

## Privacy and data minimization

Do not collect: legal name, email, phone, address, precise location, IP address in the research dataset, device fingerprint, advertising identifiers, social accounts, contacts, keyboard history, clipboard, or unrelated activity.

Collected: submitted answers, pseudonymous ids, consent flags, optional coarse metadata, timestamps.

Justification for optional metadata (all skippable):

| Field | Why it might matter | Why it is coarse |
|-------|---------------------|------------------|
| Age range | Chat spelling can differ by generation | Not exact age |
| Broad region / country | Dialect and diaspora habits | Not a city or GPS |
| Primary language | Code-switching interpretation | Short label only |
| Burmese proficiency | Literacy vs spoken use | Not a test score |
| Myanglish frequency | Habitual vs rare users | Not a log |
| Typing platform | Phone vs computer habits | Not a device id |

If a field is not needed for a specific study, leave it unused.

## Anonymization / pseudonymization

`participant_id` is `p_` plus random characters, or a researcher-issued code of the same shape. It must not be a name or email. Public release replaces it with a new opaque id and drops session ids.

## Public release and publication of examples

The sanitizer (`scripts/release_sanitize.py`) fails closed. Rows without explicit public-release consent, or with PII flags, or from non-production / non-human origin, are excluded.

## Withdrawal

Participants keep their code and can ask the researcher to withdraw. Implement the operational response (delete or suppress rows) before launch. Infrastructure stores the code so a researcher can find rows; it does not automate email contact.

## Identifying names and free-form text

Tasks tell people not to type real private names. Release checks look for emails, phones, URLs, and handles. They cannot catch every name. Human review remains required before a public dump.

Code-switching may include English brand or school names. Treat those as potentially identifying in context.

## Data retention and security

- Live stores live under `collection/var/` (gitignored).
- Raw snapshots are append-only.
- Do not commit participant JSONL.
- Do not log raw answers.
- Do not put answers in frontend source, public assets, or analytics (there is no analytics).
- Browser `localStorage` is not used for answers.

Environments: `development`, `staging`, `production`. Only production writes `origin=human`.

Production launch is **blocked** unless `ethics_launch_approved` is true, institutional and legal review statuses are `approved` or `not_required_documented`, and researcher contact fields are not placeholders. The system does **not** assume approval. Development mode still runs for engineering.

## Phase C handling of text

Annotation overlays must not rewrite raw submissions. QC flags PII and possible Zawgyi; it does not delete rows. Frozen snapshots are hashed. Public release still requires explicit consent.

## Researcher responsibilities

- Fill contact placeholders before inviting anyone.
- Host the app in a setting you can defend (HTTPS, access control).
- Do not scrape or import external text into `human/`.
- Do not present development store rows as speaker data.

## Licensing and provenance

| Material | Status |
|----------|--------|
| Schema, app, scripts | Project infrastructure |
| `data/human/` official JSONL | Empty |
| Task bank | Researcher prompts, not speaker data |
| External corpora | Not imported |
| MOW engine rows | Not MyanglishNorm items |

## Claims

Do not call this the first Myanglish dataset or system. See `LITERATURE_NOTES.md`.
