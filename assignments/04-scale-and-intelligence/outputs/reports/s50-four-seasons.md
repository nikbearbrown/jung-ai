# Copy test result: Four Seasons

**Label: Mixed.** Two archetypes share the lead. Caregiver (72) and Ruler (60) are 12 points apart and both are well ahead of Lover (45).

| | Archetype | Score (0 to 100) | Confidence |
|---|---|---|---|
| Top | **Caregiver** | 72 | medium |
| Second | **Ruler** | 60 | medium |

![Archetype wheel for this copy](s50-four-seasons-wheel.svg)

## The copy that was tested

> Discover luxury hotels and resorts worldwide with [brand] Hotels and Resorts. Plan your dream vacation, wedding, or business trip in style. Whether staying for business or leisure, discover our most inspiring properties all around the world. Our luxury villas and residences are available to purchase in the world’s most sought-after destinations. Experience the best of both worlds and explore our remarkable collection of luxury vacation homes. Discover a world that doesn’t just welcome you – but that truly knows you. Across our global collection of destinations, we invite you to experience a more personal, intuitive level of service and care where every moment is tailored to you.

- Source: https://www.fourseasons.com/ (home page), read 2026-11-30
- Length: 107 words. This is a short excerpt, not the whole page.
- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.

## The whole blend

Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.

| Archetype | Score | |
|---|---|---|
| Caregiver | 72 | `██████████████` |
| Ruler | 60 | `████████████` |
| Lover | 45 | `█████████` |
| Explorer | 35 | `███████` |
| Magician | 30 | `██████` |
| Sage | 12 | `██` |
| Everyman | 10 | `██` |
| Creator | 10 | `██` |
| Innocent | 8 | `██` |
| Hero | 8 | `██` |
| Jester | 5 | `█` |
| Rebel | 3 | `█` |

## The phrases behind the result

Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.

| # | Phrase | Signals | Why | Strength (1 to 3) |
|---|---|---|---|---|
| e1 | "Discover a world that doesn’t just welcome you – but that truly knows you." | Caregiver | personal recognition promise | 3 |
| e2 | "we invite you to experience a more personal, intuitive level of service and care" | Caregiver | attentive service promise | 2 |
| e3 | "in the world’s most sought-after destinations" | Ruler | exclusivity and prestige signal | 2 |
| e4 | "Experience the best of both worlds" | Lover | indulgent experience promise | 1 |
| e5 | "Plan your dream vacation" | Magician | dream fulfillment promise | 1 |

## Voice Coach

- Intended archetype: **Ruler**. This is the reference label for this brand on Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.
- Match: **partial**. The intended archetype is in the top two, but it does not clearly lead alone.

The copy reads as a blend, leaning more toward personal care and attentive service than toward authority and prestige. Its luxury and exclusivity signals, such as the world's most sought-after destinations, support the Ruler intent, but the guest-recognition and service-care language is the stronger voice.

Lines pulling away from the intended archetype:

| Phrase | Pulls toward | Why |
|---|---|---|
| "Discover a world that doesn’t just welcome you – but that truly knows you." | Caregiver | The promise that the brand truly knows the guest and welcomes them personally centers on attentive care, which is the Caregiver's protective role. The Ruler intent is about authority and prestige, not personal intimacy. |
| "we invite you to experience a more personal, intuitive level of service and care" | Caregiver | A more personal, intuitive level of service and care frames the brand as a nurturing host. A Ruler voice would emphasize the standard of service and command over it. |
| "Plan your dream vacation" | Magician | Dream fulfillment language promises to make wishes come true, which is the Magician's transformative role. A Ruler voice would describe success and control rather than wish-granting. |

The coach flags and explains. It does not rewrite the copy. What to change is the writer's call.

## How to read this

- A result is evidence, not a verdict. Read the phrases and decide whether you agree.
- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype. This reads the copy only.
- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been calibrated against strategists.
- The same copy can score differently on a second run. See the consistency check in the main README.

---
Run `s50-four-seasons`, 20.27 seconds through the n8n workflow `jung-ai-copy-test`, model `claude-haiku-5-5` through Claude Code headless. Full data: [`../handoffs/s50-four-seasons.json`](../handoffs/s50-four-seasons.json).
