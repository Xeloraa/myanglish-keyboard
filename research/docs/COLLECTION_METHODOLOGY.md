# Collection methodology

This note records **why** Phase B is built this way. It is not a completed literature review. Add citations after that review.

Current research question (not final):

> How do Myanmar speakers naturally represent Burmese using Latin characters (Myanglish), and how effectively can computational systems normalize those naturally occurring forms into Burmese Unicode?

Possible later refinements: unit of analysis (token vs utterance), whether punctuation is in-scope, and whether the target is everyday Burmese or a specified register.

## Prompted natural typing

A Burmese target is shown with no Latin hint. This yields aligned pairs for known meanings and supports multi-participant spelling variation on the same lemma. [citation needed: elicitation vs corpus methods]

Risk: people may type more carefully than in chat. Instructions ask for chat-like typing. No autocomplete and no engine suggestions are used, to reduce priming. [citation needed: observer / demand effects]

## Free natural input

A situation is shown; the participant types a message and then the intended Burmese. This captures wording they would actually send, not only a researcher-chosen sentence. [citation needed: communicative elicitation]

Multiple Burmese wordings are allowed. There is no single canonical target.

## Multiple participants per target

The same prompted item is given to independent participants so variation is observed rather than edited into one “correct” spelling.

## Participant-disjoint evaluation

A person has a stable spelling style. Putting the same `participant_id` in train and test can inflate scores. Splits can block on `participant`, `session`, or `source`. [citation needed: speaker-independent evaluation]

## Multiple references and ambiguity

Myanglish is many-to-many. Forcing one label hides real ambiguity. Annotation statuses and multi-reference fields keep that uncertainty visible.

## Consent-based release

Research use, public dataset release, and paper quotes are separate. The sanitizer excludes rows that are not explicitly allowed. Fail closed.

## What this phase does not claim

No participants have been recruited. No naturalistic “in the wild” log has been collected. Keyboard logging is out of scope.
