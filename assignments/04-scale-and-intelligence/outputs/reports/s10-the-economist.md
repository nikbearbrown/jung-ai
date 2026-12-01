# Copy test result: The Economist

**Label: Single.** One archetype clearly leads. Sage leads at 88, 66 points ahead of Jester.

| | Archetype | Score (0 to 100) | Confidence |
|---|---|---|---|
| Top | **Sage** | 88 | high |
| Second | **Jester** | 22 | low |

![Archetype wheel for this copy](s10-the-economist-wheel.svg)

## The copy that was tested

> The world is complex—and changing fast. A free trial of [brand] in the app offers easy access to independent, global news analysis. With articles, [brand] Insider shows, podcasts, short-form videos, games and more, the app is a simple way for curious, globally minded people to make sense of what today’s world news means for tomorrow. Start your free trial today for full access. Or you can register to read one free article in the app and one on the web every month. What does [brand] cover? [brand] reports on American and world politics, finance, economics, business, science, technology, culture and more. Why choose [brand] app?

- Source: https://apps.apple.com/us/app/the-economist-news-analysis/id1239397626 (app store), read 2026-11-30
- Length: 105 words. This is a short excerpt, not the whole page.
- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.

## The whole blend

Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.

| Archetype | Score | |
|---|---|---|
| Sage | 88 | `██████████████████` |
| Jester | 22 | `████` |
| Everyman | 18 | `████` |
| Innocent | 14 | `███` |
| Explorer | 12 | `██` |
| Ruler | 12 | `██` |
| Creator | 10 | `██` |
| Rebel | 8 | `██` |
| Magician | 8 | `██` |
| Hero | 6 | `█` |
| Caregiver | 6 | `█` |
| Lover | 4 | `█` |

## The phrases behind the result

Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.

| # | Phrase | Signals | Why | Strength (1 to 3) |
|---|---|---|---|---|
| e1 | "The world is complex—and changing fast." | Sage | framing world as complex | 2 |
| e2 | "to make sense of what today’s world news means for tomorrow" | Sage | promise of understanding the world | 3 |
| e3 | "curious, globally minded people" | Sage | curiosity-driven audience identity | 2 |
| e4 | "independent, global news analysis" | Sage | independent analysis positioning | 2 |
| e5 | "short-form videos, games and more" | Jester | playful range of formats | 1 |

## Voice Coach

- Intended archetype: **Sage**. This is the reference label for this brand on Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.
- Match: **match**. The copy reads as the intended archetype, and that archetype clearly leads.

The copy reads as Sage throughout: it frames the world as complex, promises to help readers make sense of it, and presents independent analysis for curious readers. The one lighter note, a list of formats including games, is a product inventory that doesn't shift the overall tone.

No line was flagged as pulling away.

The coach flags and explains. It does not rewrite the copy. What to change is the writer's call.

## How to read this

- A result is evidence, not a verdict. Read the phrases and decide whether you agree.
- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype. This reads the copy only.
- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been calibrated against strategists.
- The same copy can score differently on a second run. See the consistency check in the main README.

---
Run `s10-the-economist`, 16.38 seconds through the n8n workflow `jung-ai-copy-test`, model `claude-haiku-5-5` through Claude Code headless. Full data: [`../handoffs/s10-the-economist.json`](../handoffs/s10-the-economist.json).
