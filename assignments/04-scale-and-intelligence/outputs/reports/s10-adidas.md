# Copy test result: Adidas

**Label: Single.** One archetype clearly leads. Hero leads at 78, 52 points ahead of Magician.

| | Archetype | Score (0 to 100) | Confidence |
|---|---|---|---|
| Top | **Hero** | 78 | high |
| Second | **Magician** | 26 | low |

![Archetype wheel for this copy](s10-adidas-wheel.svg)

## The copy that was tested

> YOUR [brand] - MORE THAN A SHOPPING EXPERIENCE. [brand] puts you closer to the action with instant access to fashion releases, products, sports apparel, and sneakers. Discover exclusive online deals on clothes, shoes, and gear. Shop online, get athlete inspiration, stories, and app exclusives – all available on [brand]. Running, training, basketball, baseball, soccer or golf? The [brand] app has what you need and more. Whether you’re putting time in on the court, the gym, the golf course, or the track, [brand] brings you the shoes and apparel to elevate your sport and your style. [brand] brings you exclusive savings and deals on sneakers, sportswear, sports gear, and men's and women’s clothing. Online shopping for streetwear?

- Source: https://apps.apple.com/us/app/adidas-shop-shoes-clothing/id1266591536 (app store), read 2026-11-30
- Length: 116 words. This is a short excerpt, not the whole page.
- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.

## The whole blend

Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.

| Archetype | Score | |
|---|---|---|
| Hero | 78 | `████████████████` |
| Magician | 26 | `█████` |
| Rebel | 24 | `█████` |
| Everyman | 18 | `████` |
| Ruler | 16 | `███` |
| Creator | 14 | `███` |
| Explorer | 12 | `██` |
| Jester | 8 | `██` |
| Sage | 6 | `█` |
| Lover | 5 | `█` |
| Innocent | 4 | `█` |
| Caregiver | 3 | `█` |

## The phrases behind the result

Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.

| # | Phrase | Signals | Why | Strength (1 to 3) |
|---|---|---|---|---|
| e1 | "puts you closer to the action" | Hero | promise of proximity to action | 2 |
| e2 | "putting time in on the court" | Hero | dedication to athletic effort | 2 |
| e3 | "to elevate your sport and your style" | Hero | self-improvement through sport | 2 |
| e4 | "get athlete inspiration, stories, and app exclusives" | Hero | athlete role model inspiration | 2 |
| e5 | "MORE THAN A SHOPPING EXPERIENCE" | Magician | transformative brand promise | 1 |
| e6 | "Online shopping for streetwear?" | Rebel | street culture positioning | 1 |

## Voice Coach

- Intended archetype: **Hero**. This is the reference label for this brand on Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.
- Match: **match**. The copy reads as the intended archetype, and that archetype clearly leads.

The copy reads as a Hero-led sports retail pitch, built around athletes, sports, and effort to elevate performance. Its opening tagline and closing streetwear question pull toward Magician and Rebel, which weakens the focus on sport.

Lines pulling away from the intended archetype:

| Phrase | Pulls toward | Why |
|---|---|---|
| "MORE THAN A SHOPPING EXPERIENCE" | Magician | "More than a shopping experience" promises a transformation of the shopper, which is Magician's dream-making. Hero's appeal rests on proving worth through effort, not on what the brand might change. |
| "Online shopping for streetwear?" | Rebel | "Streetwear" and the question form point to Rebel's street-culture scene. The rest of the copy is about athletic performance, so this line shifts to a different audience and attitude. |

The coach flags and explains. It does not rewrite the copy. What to change is the writer's call.

## How to read this

- A result is evidence, not a verdict. Read the phrases and decide whether you agree.
- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype. This reads the copy only.
- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been calibrated against strategists.
- The same copy can score differently on a second run. See the consistency check in the main README.

---
Run `s10-adidas`, 19.98 seconds through the n8n workflow `jung-ai-copy-test`, model `claude-haiku-5-5` through Claude Code headless. Full data: [`../handoffs/s10-adidas.json`](../handoffs/s10-adidas.json).
