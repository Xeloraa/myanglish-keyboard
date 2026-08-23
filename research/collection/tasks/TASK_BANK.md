# Task bank

`task_bank.json` holds researcher-authored **prompts**. It is not participant data.

## Design

- Task A (`prompted_natural_typing`) shows Burmese only.
- Task B (`free_natural_input`) shows a situation only.
- No file in this folder may include example Myanglish such as `mingalarpar`.
- Researcher notes and expected spellings must not be added to the public JSON.

## Planned mix

The JSON `planned_distribution` field is a **target for the bank**, not an achieved dataset. No human responses exist yet.

Categories include greetings, questions, everyday talk, family, food, school, work, travel, shopping, technology, emotions, time, directions, requests, agreement, apologies, thanks, social chat, names, code-switching, multiword phrases, and ambiguous short forms.

Length tags cover short words, longer words, phrases, and sentences. Some items include numbers or a question mark.

## Assignment

Each session draws a configurable number of prompted and free tasks (default 8 + 4) without showing unused researcher fields.
