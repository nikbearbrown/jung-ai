# Copy test result: Chanel

**Label: Single.** One archetype clearly leads. Creator leads at 72, 16 points ahead of Ruler.

| | Archetype | Score (0 to 100) | Confidence |
|---|---|---|---|
| Top | **Creator** | 72 | medium |
| Second | **Ruler** | 56 | medium |

![Archetype wheel for this copy](s10-chanel-wheel.svg)

## The copy that was tested

> Enter the world of the House with the [brand] Fashion App. - Step behind-the-scenes of [brand] creation with videos, photos and latest news - Unlock the savoir-faire of the House in the Haute Couture, Métiers d’art and Ready-to-Wear collections - Explore a detailed view of looks, bags, small leather goods, shoes and more - Save your favourite Ready-to-Wear looks and accessories into wishlists - Try on sunglasses from the latest collections - Get notified about upcoming shows and events - Be informed about the arrival of collections in boutiques

- Source: https://apps.apple.com/us/app/chanel-fashion/id409934435 (app store), read 2026-11-30
- Length: 89 words. This is a short excerpt, not the whole page.
- The brand's own name was replaced with `[brand]` before scoring, so the result comes from the wording.

## The whole blend

Nobody's copy is all one archetype. These are twelve separate scores. They do not add up to 100.

| Archetype | Score | |
|---|---|---|
| Creator | 72 | `██████████████` |
| Ruler | 56 | `███████████` |
| Lover | 36 | `███████` |
| Magician | 22 | `████` |
| Sage | 20 | `████` |
| Explorer | 18 | `████` |
| Hero | 8 | `██` |
| Everyman | 6 | `█` |
| Innocent | 4 | `█` |
| Jester | 4 | `█` |
| Rebel | 3 | `█` |
| Caregiver | 2 | `` |

## The phrases behind the result

Every phrase is quoted word for word from the copy. The workflow drops any phrase it cannot find there.

| # | Phrase | Signals | Why | Strength (1 to 3) |
|---|---|---|---|---|
| e1 | "Enter the world of the House with the [brand] Fashion App." | Ruler | exclusive house prestige | 2 |
| e2 | "Step behind-the-scenes of [brand] creation with videos, photos and latest news" | Creator | behind-the-scenes creative access | 2 |
| e3 | "Unlock the savoir-faire of the House in the Haute Couture, Métiers d’art and Ready-to-Wear collections" | Creator | celebrated craft mastery | 2 |
| e4 | "Save your favourite Ready-to-Wear looks and accessories into wishlists" | Lover | desire-driven personal wanting | 1 |

## Voice Coach

- Intended archetype: **Lover**. This is the reference label for this brand on Nina's board, used here as the intent. It is one strategist's reading, not a fact about the company.
- Match: **mismatch**. The intended archetype is not in the top two.

The copy reads mainly as Creator and Ruler rather than Lover, describing access to the House, its making process, and its craft. Only the wishlist line speaks to personal wanting and desire.

Lines pulling away from the intended archetype:

| Phrase | Pulls toward | Why |
|---|---|---|
| "Enter the world of the House with the [brand] Fashion App." | Ruler | "Enter the world of the House" frames the app as access to an elite institution, which signals prestige and authority. A Lover voice would emphasize sensory pleasure and closeness, not exclusivity. |
| "Step behind-the-scenes of [brand] creation with videos, photos and latest news" | Creator | "Step behind-the-scenes of [brand] creation" centers the making process. A Creator focus on how things are made differs from a Lover focus on drawing the reader toward the object and the feeling it gives. |
| "Unlock the savoir-faire of the House in the Haute Couture, Métiers d’art and Ready-to-Wear collections" | Creator | "Savoir-faire" and "celebrated craft mastery" stress skill and expertise. A Creator emphasis on mastery differs from a Lover emphasis on pleasure and the senses. |

The coach flags and explains. It does not rewrite the copy. What to change is the writer's call.

## How to read this

- A result is evidence, not a verdict. Read the phrases and decide whether you agree.
- Copy is one input of five. Tagline, visuals, what a brand refuses to do, how it treats customers and how it acts in a crisis also carry the archetype. This reads the copy only.
- The label rule (50 to lead, 15 points to lead clearly) is a starting rule. It has not been calibrated against strategists.
- The same copy can score differently on a second run. See the consistency check in the main README.

---
Run `s10-chanel`, 19.22 seconds through the n8n workflow `jung-ai-copy-test`, model `claude-haiku-5-5` through Claude Code headless. Full data: [`../handoffs/s10-chanel.json`](../handoffs/s10-chanel.json).
