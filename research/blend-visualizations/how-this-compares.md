# How the built charts compare with the mixtures-and-drift notes

[`../../docs/visualizing-mixtures-and-drift.md`](../../docs/visualizing-mixtures-and-drift.md) arrived
after these charts were built. This lists where the two agree and where they do not. Written
30 November 2026.

## Already in line

| The notes say | What is built |
|---|---|
| Rose with wedge area proportional to share (radius ∝ √share), fixed 30° wedges | Yes. `rose()` in `build.py` uses `radius = R * sqrt(share / smax)`. |
| One shared radial scale across small multiples | Yes, in the over-time roses. |
| Group the wheel by the four quadrants | Yes. The chart order puts each group in one quarter. |
| Never rely on twelve colors | Yes. Color marks only the first and second archetype. |
| Pair every radial view with a straight one | Partly. The radial time chart sits beside a plain grid, and stacked shares and a rank chart exist. A plain 100% stacked bar per brand is not built. |
| Waffle for 80/20, ternary for thirds, with the hidden remainder shown | Both built. Check that the ternary shows how much the three account for. |
| Show how archetypal the text is at all, next to any share chart | Partly. A "signal strength" bar shows the top independent score. That is not the same thing as archetypality from a NONE category. |
| Show uncertainty | Yes, as the range across three readings. Not as a bootstrap interval. |

## Different

| Topic | The notes | What is built | What it would take |
|---|---|---|---|
| Order within each quarter | Innocent, Sage, Explorer · Rebel, Magician, Hero · Lover, Jester, Everyman · Caregiver, Ruler, Creator (the majority cycle on the published wheels) | Innocent, Explorer, Sage · Hero, Rebel, Magician · Everyman, Lover, Jester · Caregiver, Creator, Ruler | Change `GROUPS` in `build.py` and rebuild. Same quarters, same oppositions; only the order inside each quarter moves. |
| What a share means | A 13-part allocation per chunk, with NONE, so shares are measured | Twelve independent 0 to 100 scores per whole excerpt, normalized into shares for display. The notes call this kind of renormalizing ad hoc. | A different scoring prompt (the constant-sum prompt in Part 2.5), scored per chunk. This is a change to the scorer, not to the charts. |
| Repeats | At least five runs per chunk, order of archetypes shuffled each time | Three readings per excerpt, fixed order | More model calls; shuffle in the prompt builder. |
| Rings in the radial time chart | Equal-area rings with an inner hole | Not checked against that rule | Check `build.py` and fix if the rings are equal-width. |
| Color | Four hue families, three lightness steps each | One red, one blue, greys | A deliberate difference: the project's identity rule is color for emphasis only. Worth deciding once. |

## Not built

- **Compass view** (one point per text from the weighted vector sum) and the **harmony/tension map**
  (entropy against focus). These can be drawn from `../brand-breakdowns/data/readings.jsonl` today,
  with the caveat that they only mean something once the order is settled.
- **Compass trajectory** over time for Nike, NASA and Apple.
- **Per-archetype line charts** with intervals, and an archetypality track.
- **Evidence drill-down** and **word-shift graphs**. The quoted phrases exist in the Assignment 4
  hand-offs, so drill-down is a display job.
- **The test of the wheel itself** (does the data arrange the twelve in a circle in the claimed
  order). It needs many more brands than the four scored here.

## What the notes change about the findings so far

The Nike and NASA breakdowns in [`../brand-breakdowns/`](../brand-breakdowns/) are shares derived
from independent scores, on whole excerpts, with no NONE category, three readings, and mixed page
types across years. By the notes' own standard that is a first look, not a measurement. The
direction is likely to hold where the gaps are large (NASA reads as Explorer) and should not be
trusted where they are small (most of Nike).
