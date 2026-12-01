# Jung AI: showing a blend of archetypes

[Open the visualization gallery](../visualizations/) for the previews and suggested uses.

Suggested 30 November 2026. Nobody's copy is all one archetype. A brand or a person is a
combination, and the current result screens show only the top two. These are ways to show the whole
blend. These are visualization prototypes, not shipped screens.

## One decision comes first

What do the twelve numbers mean?

- **Shares of one whole.** The twelve scores add to 100 ("62% Explorer, 21% Sage…"). Easy to read
  and good for blend bars, but a high share for one archetype forces the others down, even when the
  copy is strong on two at once.
- **Twelve independent scores.** Each archetype gets its own 0 to 100 alignment score (all 12 are
  scored on every run; decided 30 November 2026). Copy can score high on two archetypes, or low on all twelve, which is exactly
  what Mixed and Confused mean. Good for the wheel.

The wheel works with either. The blend bar needs shares. Independent scores are the more honest
fit for the Single, Mixed and Confused labels, and a separate passage-level count can be used to show a blend. Do not normalize scores into percentages and label them as measured text prevalence.

## The suggestions

| # | Visualization | What it shows | Best for |
|---|---|---|---|
| 1 | **Archetype wheel** | Twelve spokes, one per archetype, with the scores joined into a shape. A spike is Single, a two-pointed shape is Mixed, a small round blob is Confused. | The signature picture of a result. The three labels become three recognizable shapes. |
| 2 | **Blend bar** | One horizontal bar split into segments by share, largest first, small ones folded into "Other." | The one-line summary, and results on a phone. |
| 3 | **Intended against actual** | Two shapes on the same wheel: the archetype mix you meant, from the quiz, and the mix your copy expresses. The space between them is the gap. | The "compare it to your intent" step. |
| 4 | **Four-motivation balance** | The twelve rolled up into the four groups the wireframes already use (Independence, Mastery, Belonging, Stability), as four bars or a square. | A first read for someone who does not know the twelve yet. |
| 5 | **Phrase strip** | The pasted copy with each signal phrase tagged by archetype, and a thin strip above it showing where in the text each archetype speaks. | Evidence. It shows where the blend comes from and which lines to change. |
| 6 | **Drift over time** | A stacked area or a row of small wheels across posts or weeks. | Brand teams watching many posts (the "archetype tracking over time" item on the Later list). |
| 7 | **Channel grid** | A heatmap: rows are channels or documents (website, ads, LinkedIn, résumé), columns are the twelve archetypes. | Spotting a brand that is a Sage on its site and a Jester on social. |
| 8 | **Pull map** | The top three archetypes at the corners of a triangle with one dot placed by their relative pull. | Mixed results, where the question is how far the copy leans each way. |

## Recommended starting set

The wheel (1), the blend bar (2) and intended against actual (3). Together they say what the blend
is, in one line and in one picture, and how far it sits from what was meant. The phrase strip (5) is
already half-present in the wireframes as "The phrases behind each archetype."

## Things to keep true

- Twelve colors cannot all be told apart. Use position on the wheel and a text label for identity,
  and keep color for emphasis: the top archetype, the second, and gray for the rest. The wireframes
  already follow this rule for phrase tags (letter tag plus underline style, WCAG 1.4.1).
- Fix the order of the twelve around the wheel and never re-sort it by score, so the same shape
  always means the same thing.
- Put archetypes from the same motivation group next to each other on the wheel, so a blend of
  neighbors looks like a lean and a blend of opposites looks like a split.
- Show confidence as well as score. A shape drawn from 40 words of copy should look less certain
  than one drawn from 4,000.

## Drawn so far

Five of these are drawn as SVG files in [`../visualizations/`](../visualizations/), with made-up
scores. Drag any of them onto a Figma or FigJam canvas and it arrives as editable shapes and text.
`python3 visualizations/make_svgs.py` redraws them.

| File | Shows |
|---|---|
| [01-archetype-wheel-three-labels.svg](../visualizations/01-archetype-wheel-three-labels.svg) | The wheel, as Single, Mixed and Confused |
| [02-blend-bar.svg](../visualizations/02-blend-bar.svg) | The blend bar |
| [03-intended-vs-actual.svg](../visualizations/03-intended-vs-actual.svg) | Intended against actual |
| [04-drift-over-time.svg](../visualizations/04-drift-over-time.svg) | Drift over time, as four small wheels |
| [05-channel-grid.svg](../visualizations/05-channel-grid.svg) | The channel grid |

![The archetype wheel as Single, Mixed and Confused](../visualizations/01-archetype-wheel-three-labels.svg)

![Intended against actual](../visualizations/03-intended-vs-actual.svg)

## Evidence-backed visualization pilot

[Compare Nike and NASA in three views](../visualizations/archetype-evidence/): composition bars, a heatmap, and Nightingale-style polar-area roses. The source registry and annotated passages let you check each count. The earlier SVGs above use illustrative scores; the pilot uses selected passages from dated official pages.
