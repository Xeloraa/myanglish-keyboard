# Tokenization comparison (optional)

**NOT the primary project.** Scaffolding only.

Compare, on the same strings when they exist:

- Burmese script
- natural Myanglish (`origin=human` only)
- deterministic romanization (`origin=synthetic` or an explicit table output)

Metrics:

- character count
- UTF-8 byte count
- token count (tokenizer-dependent)
- token fertility = tokens / words (whitespace words; weak for Burmese)

## Translation

Translating Myanglish or Burmese into English before modeling is a **separate task**. It is lossy: particles, honorifics, and ambiguity do not survive. This experiment does **not** use English pivoting.

## Claims

Do not claim that Myanglish reduces LLM cost unless these measurements, on real text, support it.

```
python research/experiments/tokenization/scripts/token_stats.py
```

Zero human data → `NO HUMAN DATA AVAILABLE`.
