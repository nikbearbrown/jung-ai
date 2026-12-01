# Copy test result: Pinterest

**Label: Mixed.** Two archetypes share the lead. Creator (72) and Magician (66) are 6 points apart and both are well ahead of Explorer (48).

| | Archetype | Score (0 to 100) | Confidence |
|---|---|---|---|
| Top | **Creator** | 72 | medium |
| Second | **Magician** | 66 | medium |

![Archetype wheel for this copy](s10-pinterest-wheel.svg)

## The copy that was tested

> [brand] is a place of endless possibilities. You can: - Discover everyday inspiration - Shop styles you love - Try and learn something new Create boards, save Pins and make collages of all your inspiration. Unlock billions of ideas, from fashion tips and easy recipes to DIY projects and fresh ways to redo your space. Creating the life you love? It's Possible.

- Source: https://apps.apple.com/us/app/pinterest/id429047995 (app store), read 2026-11-30
- Length: 62 words. This is a short excerpt, not the whole page.
- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.

## The whole blend

Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.

| Archetype | Score | |
|---|---|---|
| Creator | 72 | `██████████████` |
| Magician | 66 | `█████████████` |
| Explorer | 48 | `██████████` |
| Sage | 22 | `████` |
| Lover | 15 | `███` |
| Everyman | 12 | `██` |
| Innocent | 10 | `██` |
| Jester | 8 | `██` |
| Caregiver | 6 | `█` |
| Ruler | 5 | `█` |
| Hero | 4 | `█` |
| Rebel | 3 | `█` |

## The phrases behind the result

Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.

| # | Phrase | Signals | Why | Strength (1 to 3) |
|---|---|---|---|---|
| e1 | "Creating the life you love?" | Magician | promise of transformation | 3 |
| e2 | "[brand] is a place of endless possibilities." | Magician | promise of limitless possibility | 2 |
| e3 | "Create boards, save Pins and make collages of all your inspiration" | Creator | tools for personal creation | 2 |
| e4 | "Unlock billions of ideas" | Creator | abundance of ideas | 2 |
| e5 | "Try and learn something new" | Explorer | invitation to try new things | 1 |
| e6 | "Discover everyday inspiration" | Explorer | invitation to discover | 1 |

## Voice Coach

- Intended archetype: **Creator**. This is the reference label for this brand on Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.
- Match: **partial**. The intended archetype is in the top two, but it does not clearly lead alone.

The copy's tools for making boards, collages and pins, along with its abundance of ideas, sound like Creator. Its promise language and invitations to discover and try new things pull toward Magician and Explorer.

Lines pulling away from the intended archetype:

| Phrase | Pulls toward | Why |
|---|---|---|
| "Creating the life you love?" | Magician | The promise that the reader's life can be transformed is Magician wish-fulfilment. Creator is about making something of lasting value with one's own hands, not about a changed life being delivered. |
| "[brand] is a place of endless possibilities." | Magician | 'Endless possibilities' promises limitless magic rather than making. Creator focuses on building specific things, so this reads more like Magician's dream-making. |
| "Try and learn something new" | Explorer | Inviting readers to try and learn new things points to Explorer's search for new experience. Creator's emphasis is on the act of making, not on the novelty of trying. |
| "Discover everyday inspiration" | Explorer | Discovery language frames the reader as someone finding things, which is Explorer's core motivation. Creator frames the reader as someone who makes. |

The coach flags and explains. It does not rewrite the copy. What to change is the writer's call.

## How to read this

- A result is evidence, not a verdict. Read the phrases and decide whether you agree.
- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype. This reads the copy only.
- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been calibrated against strategists.
- The same copy can score differently on a second run. See the consistency check in the main README.

---
Run `s10-pinterest`, 19.62 seconds through the n8n workflow `jung-ai-copy-test`, model `claude-haiku-5-5` through Claude Code headless. Full data: [`../handoffs/s10-pinterest.json`](../handoffs/s10-pinterest.json).
