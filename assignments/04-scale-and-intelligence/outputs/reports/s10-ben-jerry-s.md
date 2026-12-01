# Copy test result: Ben & Jerry's

**Label: Confused.** No archetype leads. Caregiver (62) leads Jester (58) by 4 and Jester leads Rebel (45) by 13, so neither one nor two archetypes clearly lead.

| | Archetype | Score (0 to 100) | Confidence |
|---|---|---|---|
| Top | **Caregiver** | 62 | medium |
| Second | **Jester** | 58 | medium |

![Archetype wheel for this copy](s10-ben-jerry-s-wheel.svg)

## The copy that was tested

> Official site for [brand] super premium ice cream, frozen yogurt, sorbet, and non-dairy. Peace, Love, & Ice Cream. Order All Your Favorites for Dough-livery! Find your closest retailer or delivery partner today. Find your favorite flavors at a Scoop Shop near you. We build awareness and support for the social & environmental issues that we feel strongly about. Find out how you can help. Join us in demanding that Congress act — because every person deserves to live with safety, dignity, and equal protection under the law. Let’s go for a dip!

- Source: https://www.benjerry.com/ (home page), read 2026-11-30
- Length: 92 words. This is a short excerpt, not the whole page.
- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.

## The whole blend

Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.

| Archetype | Score | |
|---|---|---|
| Caregiver | 62 | `████████████` |
| Jester | 58 | `████████████` |
| Rebel | 45 | `█████████` |
| Innocent | 28 | `██████` |
| Lover | 24 | `█████` |
| Everyman | 22 | `████` |
| Hero | 18 | `████` |
| Sage | 10 | `██` |
| Explorer | 8 | `██` |
| Magician | 8 | `██` |
| Creator | 5 | `█` |
| Ruler | 5 | `█` |

## The phrases behind the result

Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.

| # | Phrase | Signals | Why | Strength (1 to 3) |
|---|---|---|---|---|
| e1 | "Peace, Love, & Ice Cream." | Innocent | utopian peace-and-love slogan | 2 |
| e2 | "Join us in demanding that Congress act" | Rebel | confrontational demand on institutions | 3 |
| e3 | "We build awareness and support for the social & environmental issues" | Caregiver | cause-driven care for society | 2 |
| e4 | "every person deserves to live with safety, dignity, and equal protection under the law" | Caregiver | promise of protection for all | 2 |
| e5 | "Order All Your Favorites for Dough-livery!" | Jester | playful pun wordplay | 2 |
| e6 | "Let’s go for a dip!" | Jester | playful invitation to enjoy | 2 |

## Voice Coach

- Intended archetype: **Jester**. This is the reference label for this brand on Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.
- Match: **partial**. The intended archetype is in the top two, but it does not clearly lead alone.

The copy opens with playful lines like the dough-livery pun and the invitation to go for a dip, which fit the Jester. The later sections on social causes, a demand that Congress act, and legal protection shift the voice toward Caregiver and Rebel.

Lines pulling away from the intended archetype:

| Phrase | Pulls toward | Why |
|---|---|---|
| "Join us in demanding that Congress act" | Rebel | A direct demand that Congress act signals Rebel's challenge to institutions. Jester's voice is about playful enjoyment, not pressing for political change. |
| "We build awareness and support for the social & environmental issues" | Caregiver | Building awareness and support for social and environmental causes is Caregiver's concern for society. Jester's tone is light and focused on the moment, not on causes. |
| "every person deserves to live with safety, dignity, and equal protection under the law" | Caregiver | Promising safety, dignity, and protection for every person is Caregiver's pledge of care. Jester rarely speaks in terms of universal protection. |

The coach flags and explains. It does not rewrite the copy. What to change is the writer's call.

## How to read this

- A result is evidence, not a verdict. Read the phrases and decide whether you agree.
- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype. This reads the copy only.
- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been calibrated against strategists.
- The same copy can score differently on a second run. See the consistency check in the main README.

---
Run `s10-ben-jerry-s`, 20.7 seconds through the n8n workflow `jung-ai-copy-test`, model `claude-haiku-5-5` through Claude Code headless. Full data: [`../handoffs/s10-ben-jerry-s.json`](../handoffs/s10-ben-jerry-s.json).
