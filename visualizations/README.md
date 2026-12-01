# Suggested visualizations for Jung AI

A gallery to choose from. Each view answers a different question; none is a required screen. The standalone examples use fictional inputs. The [Nike and NASA pilot](archetype-evidence/) uses selected excerpts from dated official pages and is not a brand-wide estimate.

**Start with:** a composition bar for the snapshot, a heatmap or aligned lines for change over time, and an evidence strip that opens from any chart. Use the roses as an alternate view when the circular format helps the story.

## Show the archetype mix

| If the reader asks… | Suggested view | What the encoding means |
|---|---|---|
| How much of the sampled text reads as each archetype? | [100% composition bar](02-blend-bar.svg) | Width is share of eligible passages. An 80/20 split could mean 8 of 10 passages and 2 of 10. Keep Unclear in the denominator. |
| Does the copy have one strong alignment, several, or none? | [Twelve-spoke wheel](01-archetype-wheel-three-labels.svg) | Spokes are independent rubric scores, not quantities adding to 100. Keep archetype order fixed. |
| What if we start with four groups instead of twelve? | [Four-motivation balance](06-motivation-balance.svg) | Bars group the passage counts into Independence, Mastery, Belonging and Stability. Open a group to see its three archetypes. |
| How does the mix divide across the three strongest categories? | [Three-archetype pull map](08-ternary-mix.svg) | The triangle normalizes only the displayed three. Display how much of the original sample those three cover. |

![Illustrative composition bar showing four labeled percentages](02-blend-bar.svg)

## Compare intent, channels and consistency

| If the reader asks… | Suggested view | What the encoding means |
|---|---|---|
| Does the copy express what the team intended? | [Intended vs. actual wheel](03-intended-vs-actual.svg) | Use the same scale for each outline. Compare with a stated, documented intent, not a third-party brand label. |
| Does the same brand sound different across channels? | [Channel heatmap](05-channel-grid.svg) | Each cell is an archetype score or a passage share, as labeled. Match periods; show coverage and keep channels separate. |
| Does it align with an archetype and still sound like the brand? | [Archetype fit vs. brand consistency](11-archetype-and-consistency.svg) | A horizontal position for consistency with a defined brand reference and a vertical position for alignment. Neither axis implies the other. [Method notes](../docs/consistency-second-axis.md). |

![Illustrative scatterplot: one campaign has high archetype fit but low brand consistency](11-archetype-and-consistency.svg)

## See how it changes over time

| If the reader asks… | Suggested view | What the encoding means |
|---|---|---|
| Which archetype changed, by how much, and when? | [Aligned time-series lines](09-time-series.svg) or [period heatmap](archetype-evidence/#what-the-text-says) | Use common scales, dated bins and visible counts. Break lines at missing periods. Use small-multiple lines if many archetypes are shown. |
| How does the whole mix move together? | [100% stacked area](13-composition-through-time.svg) | Use only a regular series of comparable, complete bins. Pair with a heatmap or aligned lines for exact comparisons. |
| How does the shape of the independent score profile change? | [Small-multiple wheels](04-drift-over-time.svg) | One wheel per period; same spoke order and scale. |
| How do different periods look as radial snapshots? | [Nightingale-style roses by period](archetype-evidence/pilot-views.svg) | Archetype positions stay fixed; wedge area represents its share. Every period has the same scale. |
| Is the same month stronger in recurring seasons? | [Calendar roses by archetype](10-seasonal-roses.svg) | Month fixes the angle. Draw one ring per archetype and year being compared. Use area proportional to share and show missing months distinctly. |

![Illustrative monthly lines with sample counts and a break where no data was available](09-time-series.svg)

![Two illustrative monthly Nightingale-style charts using the same area scale](10-seasonal-roses.svg)

## Show the evidence and define the labels

| If the reader asks… | Suggested view | What the encoding means |
|---|---|---|
| What in the copy earned this label? | [Evidence strip](07-phrase-evidence.svg) and [coded passage table](archetype-evidence/evidence.tsv) | Show the passage, motive, alternate reading and source/date. Keep unclear passages available for review. |
| What does each of the twelve mean? | [Taxonomy key and source cards](12-taxonomy-and-evidence-cards.svg) | A fixed-order wheel or card grid explains each category. Logos and example brands are interpretive references, not prevalence data. [Reference taxonomy](../docs/archetype-system.md). |

![Illustrative annotated text with Hero, Sage and Unclear examples](07-phrase-evidence.svg)

## Try the same data three ways

The [Nike and NASA pilot](archetype-evidence/) shows the same 36 selected passages as composition bars, a heatmap, and polar-area roses. The [source registry](archetype-evidence/sources.tsv), [reference mappings](archetype-evidence/expert-mappings.tsv), and [numeric shares and denominators](archetype-evidence/mix-by-period.tsv) are linked for inspection.

![Nike and NASA passage counts visualized as bars, a heatmap and polar-area roses](archetype-evidence/pilot-views.svg)

For any chart: keep the denominator visible, distinguish a measured zero from missing evidence, state the takeaway in words, and let readers reach the evidence. Do not use independent alignment scores as if they were passage shares. SVGs are available for Figma import; this folder does not imply a new board or shipped UI.

Regenerate from the repository root:

```sh
python3 visualizations/make_svgs.py
python3 visualizations/make_options.py
python3 visualizations/archetype-evidence/make_pilot.py
```

## Research variants and further options

The [extended chart collection](../research/blend-visualizations/) includes a [local chart explorer](../research/blend-visualizations/explorer.html), with [data provenance for each chart](../research/blend-visualizations/data-status.md). It uses model-scored source texts. Its “shares” are normalized scores; they are not the hand-coded passage shares in our Nike/NASA pilot. See [measurement and positioning notes](measurement-and-positioning.md) for the three different quantities and how to label them.

| If the reader asks… | Suggested view | Status and caveat |
|---|---|---|
| Can I see an 80/20 split as units? | [Waffle chart](../research/blend-visualizations/svg/f1-waffle.svg) | Existing model-score example. Best for a few categories; explain the denominator and rounding. |
| Is less of the copy archetypal even though the mix looks the same? | [Coverage beside the conditional mix](14-coverage-and-mix.svg) | Fictional preview. Keep eligible, no-signal, and uncertain counts visible. |
| Can I compare a long sequence on a single circle? | [Polar heatmap](../research/blend-visualizations/svg/c-radial-time-nasa.svg) | Existing research chart paired with a plain grid. For an equal-area-ring variant, use radius boundaries spaced linearly in squared radius, label time direction, and show missing bins. |
| Did the leading label switch? How stable was it? | [Bump chart](../research/blend-visualizations/svg/e-bump-rank-nike.svg) and [dot-and-range chart](../research/blend-visualizations/svg/h-dot-range.svg) | Existing research charts for rank and repeat-run spread. Rank hides magnitude; repeat spread is not population uncertainty. |
| What are the four families and their subcategories in one snapshot? | **Sunburst** | Concept. Inner ring = family; outer ring = archetype. Segment angles shift with share, so prefer aligned bars for comparisons. |
| Where might comparable organizations sit, and how did they move? | **Compass and trajectory** | Experimental concept. Use a named angle scheme, put full compositions beside points, and do not infer opposition or “white space” without validation. |
| Is a centered compass point diffuse or pulled in two directions? | **Entropy vs. vector length** | Experimental concept. Compare both summaries and the underlying shares. No validated “harmony” or “tension” thresholds. |
| Do long-term change and recurring seasons coexist? | **Seasonal spiral** | Concept for multiple complete years. One turn per year, consistent season angle; include a linear equivalent. Animation is a presentation option only; preserve the static view. |
| What words changed between two matching samples? | **Word-shift chart with passage drill-down** | Concept. Show which words drove a chosen lexical statistic, then open their passages. It does not explain why the scorer or the brand shifted. |

![Fictional example: 80/20 conditional mix at both 50% and 100% signal coverage](14-coverage-and-mix.svg)
