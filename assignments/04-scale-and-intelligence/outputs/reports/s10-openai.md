# Copy test result: OpenAI

**Label: Single.** One archetype clearly leads. Creator leads at 72, 27 points ahead of Sage.

| | Archetype | Score (0 to 100) | Confidence |
|---|---|---|---|
| Top | **Creator** | 72 | medium |
| Second | **Sage** | 45 | low |

![Archetype wheel for this copy](s10-openai-wheel.svg)

## The copy that was tested

> Introducing ChatGPT for iOS: [brand] latest advancements at your fingertips. This official app is free, syncs your history across devices, and brings you the latest from [brand], including the new image generator. With ChatGPT in your pocket, you’ll find: · Image generation–Generate original images from a description, or transform existing ones with a few simple words. · Advanced Voice Mode–Tap the soundwave icon to have a real-time convo on the go. Settle a dinner table debate, or practice a new language. · Photo upload—Snap or upload a picture to transcribe a handwritten recipe or get info about a landmark. · Creative inspiration—Find custom birthday gift ideas or create a personalized greeting card.

- Source: https://apps.apple.com/us/app/chatgpt/id6448311069 (app store), read 2026-11-30
- Length: 112 words. This is a short excerpt, not the whole page.
- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.

## The whole blend

Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.

| Archetype | Score | |
|---|---|---|
| Creator | 72 | `██████████████` |
| Sage | 45 | `█████████` |
| Everyman | 30 | `██████` |
| Explorer | 25 | `█████` |
| Magician | 25 | `█████` |
| Ruler | 15 | `███` |
| Jester | 12 | `██` |
| Innocent | 10 | `██` |
| Caregiver | 8 | `██` |
| Hero | 5 | `█` |
| Lover | 5 | `█` |
| Rebel | 3 | `█` |

## The phrases behind the result

Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.

| # | Phrase | Signals | Why | Strength (1 to 3) |
|---|---|---|---|---|
| e1 | "Generate original images from a description" | Creator | original creation promise | 2 |
| e2 | "Find custom birthday gift ideas or create a personalized greeting card" | Creator | personal creation invitation | 2 |
| e3 | "Settle a dinner table debate, or practice a new language" | Sage | everyday learning and debate | 2 |
| e4 | "get info about a landmark" | Explorer | discovery through everyday tasks | 1 |
| e5 | "Tap the soundwave icon to have a real-time convo on the go" | Everyman | casual conversational companionship | 1 |

## Voice Coach

- Intended archetype: **Magician**. This is the reference label for this brand on Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.
- Match: **mismatch**. The intended archetype is not in the top two.

The copy reads as a practical feature list that stresses creating things and gaining knowledge. Its Magician touches, such as "at your fingertips" and the image generator, appear only faintly against that focus.

Lines pulling away from the intended archetype:

| Phrase | Pulls toward | Why |
|---|---|---|
| "Generate original images from a description" | Creator | Framing the feature as making "original images" centers on producing something new and lasting. Magician's promise is making a dream real, not building an artifact to keep. |
| "Find custom birthday gift ideas or create a personalized greeting card" | Creator | Personal gift ideas and custom greeting cards invite the reader to make something meaningful for others. That is Creator's craft, not Magician's transformation of wishes into reality. |
| "Settle a dinner table debate, or practice a new language" | Sage | Settling debates and practicing a language emphasize learning and knowledge. Sage seeks understanding, while Magician seeks to make the impossible happen. |

The coach flags and explains. It does not rewrite the copy. What to change is the writer's call.

## How to read this

- A result is evidence, not a verdict. Read the phrases and decide whether you agree.
- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype. This reads the copy only.
- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been calibrated against strategists.
- The same copy can score differently on a second run. See the consistency check in the main README.

---
Run `s10-openai`, 22.77 seconds through the n8n workflow `jung-ai-copy-test`, model `claude-haiku-5-5` through Claude Code headless. Full data: [`../handoffs/s10-openai.json`](../handoffs/s10-openai.json).
