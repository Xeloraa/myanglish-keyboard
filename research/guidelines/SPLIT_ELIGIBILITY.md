# Split eligibility policy

**IMPLEMENTED** in `myanglishnorm/eligibility.py`. Applied counts: **[NOT YET AVAILABLE]**.

| Role | Eligible |
|------|----------|
| Training | `origin=human`, gold, `confirmed` / `probable` / `ambiguous`, ambiguity class clear / multi_reference / ambiguous, research use allowed |
| Development | Same as training |
| Official test | gold, `confirmed` / `probable` only, ambiguity class **clear** or **multi_reference** (not AMBIGUOUS / UNRESOLVED) |
| Diagnostic test | includes ambiguous, unresolved, OOV, code-switch; never rejected |

Rejected rows never enter train, dev, or test.

UNRESOLVED and AMBIGUOUS (context does not decide) are **not** forced into a single official-test answer.

MULTI_REFERENCE is official-test eligible: several valid Burmese outputs.

Non-human origins never enter official human splits.
