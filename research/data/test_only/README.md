# Test-only fixtures

These rows exist so schema, split, and metric unit tests have something to parse.

- `origin` is always `test_only`
- They are **not** speaker-collected
- They are **not** a MyanglishNorm release
- They must never be reported as benchmark scores

The Burmese strings are project-authored development examples already used in engine tests (`mingalarpar`, `myanmar`, and similar). They are labeled generated/test-only, not human.
