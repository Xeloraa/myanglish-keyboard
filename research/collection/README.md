# Participant collection app

Local, engine-free web app for **consented** Myanglish collection.

**No human participant data has been collected yet.**

## What this is

A researcher-hosted page. Participants do **not** install the Android keyboard. The production `MyanglishEngine` is not imported and does not suggest spellings.

Only explicitly submitted answers are stored.

## Modes

| Mode | Store | `origin` on write |
|------|--------|-------------------|
| `development` (default) | `var/development/` | `test_only` |
| `staging` | `var/staging/` | `test_only` |
| `production` | `var/production/` | `human` |

Development and staging writes are **not** official human data.

## How to run (after ethics approval)

1. Replace placeholders in `config.json` or `config.local.json`.
2. Confirm `minimum_participant_age` for your jurisdiction.
3. Set `mode` to `production` only when you are ready to collect real data.
4. From the repo root:

```
python research/collection/server.py
```

Open the printed `http://127.0.0.1:8765` URL. Bind beyond localhost only if you understand the hosting and legal setting.

## What is collected

See `../docs/ETHICS.md` and `protocol/PARTICIPANT_INFO.md`.

Not collected: name, email, phone, address, IP, device fingerprint, keyboard history, clipboard, analytics.

## What is not implemented here

- Recruitment
- Hosting / HTTPS deployment
- Automatic keyboard logging
- Gold annotation (see `../annotation/`)
