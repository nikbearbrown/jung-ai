# Copy test result: innocent drinks

**Label: Single.** One archetype clearly leads. Caregiver leads at 58, 16 points ahead of Hero.

| | Archetype | Score (0 to 100) | Confidence |
|---|---|---|---|
| Top | **Caregiver** | 58 | medium |
| Second | **Hero** | 42 | low |

![Archetype wheel for this copy](s1-innocent-drinks-wheel.svg)

## The copy that was tested

> We're [brand] and we make natural, tasty little drinks. Find out more about our big dreams to help people and the planet. give us a follow. Since we started doing business back in 1999, we've been committed to doing it in the right way – standing up for what matters and leaving things better than we find them. We've been a proud B Corp since 2018, meaning we're officially using business as a force for good. And we put people and the planet at the heart of everything we do, like giving 10% of our profits to good causes and building our all-electric drinks factory, the Blender. People say we're weirdly obsessed with fruit and veg.

- Source: https://www.innocentdrinks.co.uk/ (home page), read 2026-11-30
- Length: 116 words. This is a short excerpt, not the whole page.
- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.

## The whole blend

Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.

| Archetype | Score | |
|---|---|---|
| Caregiver | 58 | `████████████` |
| Hero | 42 | `████████` |
| Innocent | 30 | `██████` |
| Jester | 30 | `██████` |
| Magician | 22 | `████` |
| Creator | 14 | `███` |
| Sage | 12 | `██` |
| Everyman | 8 | `██` |
| Rebel | 6 | `█` |
| Ruler | 6 | `█` |
| Explorer | 5 | `█` |
| Lover | 4 | `█` |

## The phrases behind the result

Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.

| # | Phrase | Signals | Why | Strength (1 to 3) |
|---|---|---|---|---|
| e1 | "we make natural, tasty little drinks" | Innocent | simple wholesome product voice | 2 |
| e2 | "Find out more about our big dreams to help people and the planet" | Caregiver | care for people and planet | 2 |
| e3 | "standing up for what matters and leaving things better than we find them" | Hero | principled stand for what matters | 2 |
| e4 | "using business as a force for good" | Hero | business as force for good | 2 |
| e5 | "giving 10% of our profits to good causes" | Caregiver | profits given to causes | 2 |
| e6 | "People say we're weirdly obsessed with fruit and veg." | Jester | playful self-aware quirk | 3 |

## Voice Coach

- Intended archetype: **Innocent**. This is the reference label for this brand on Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.
- Match: **mismatch**. The intended archetype is not in the top two.

The copy describes simple, tasty drinks in an Innocent way, but most of it focuses on purpose, causes, and standards, which read as Caregiver and Hero. The result is a socially committed brand voice more than a pure, unforced one.

Lines pulling away from the intended archetype:

| Phrase | Pulls toward | Why |
|---|---|---|
| "Find out more about our big dreams to help people and the planet" | Caregiver | Talk of "big dreams to help people and the planet" centres on caring for others, which is Caregiver's protective purpose rather than Innocent's simple pleasure in good things. |
| "standing up for what matters and leaving things better than we find them" | Hero | "Standing up for what matters" frames the brand as taking a principled stand, a Hero's proof of worth through action, not the unforced goodness of Innocent. |
| "using business as a force for good" | Hero | "Using business as a force for good" is a mission-driven claim about changing the world through effort, which reads as Hero rather than Innocent's uncomplicated optimism. |
| "giving 10% of our profits to good causes" | Caregiver | Giving a share of profits to causes signals care for others through giving back, a Caregiver act, where Innocent would stay with the product and its simplicity. |
| "People say we're weirdly obsessed with fruit and veg." | Jester | The self-aware joke about being "weirdly obsessed" with fruit and veg is playful teasing that puts fun first, a Jester move rather than Innocent's earnest simplicity. |

The coach flags and explains. It does not rewrite the copy. What to change is the writer's call.

## How to read this

- A result is evidence, not a verdict. Read the phrases and decide whether you agree.
- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype. This reads the copy only.
- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been calibrated against strategists.
- The same copy can score differently on a second run. See the consistency check in the main README.

---
Run `s1-innocent-drinks`, 21.29 seconds through the n8n workflow `jung-ai-copy-test`, model `claude-haiku-5-5` through Claude Code headless. Full data: [`../handoffs/s1-innocent-drinks.json`](../handoffs/s1-innocent-drinks.json).
