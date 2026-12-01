# Showing a blend of archetypes, and showing it change

Research and working charts for Jung AI, 30 November 2026. Requested by Nik Bear Brown: "Somebody
might be 20% this and 80% that, or in thirds or in fourths. Also, over time, with something like a
radial chart or a Nightingale chart, allow the visualization of the percent of an archetype in
actual text over time."

## Summary

- Published archetype wheels put one brand in one slice. These charts do the opposite. They show
  the whole blend of one text, and the blend of one brand across dates and kinds of copy.
- **Every chart here is drawn from real scored copy.** One-text charts use texts read three times in
  Assignments 4 and 6B. Over-time and by-genre charts use
  `research/brand-breakdowns/data/readings.jsonl` (NASA, Nike and Apple over time; NASA, Nike, Apple
  and Dove by genre). [`data-status.md`](data-status.md) is rewritten on every build and says what the
  last run used. If the dated texts go missing, the over-time charts fall back to a made-up sample
  with "ILLUSTRATIVE — not real data" printed across the chart.
- **The Nightingale chart (polar area chart, "rose") works for one text.** Twelve fixed sectors,
  sector area in proportion to share, first and second named. It is a picture, not a measuring
  tool: people judge area poorly.
- **For change over time, a row of small roses is the best answer to the request**, and a plain
  grid of numbers (heatmap) is the most accurate. The radial time chart is built, and it is the
  weakest of the set. It is shown beside the plain grid so the two can be compared.
- **Shares hide weak signal.** The tool gives twelve independent 0 to 100 scores. Shares are those
  scores scaled to add to 100. A text that is weak on all twelve gets the same kind of share chart
  as a strong one. So every share chart here carries a signal-strength bar (the top score, with a
  mark at 50).
- **Ranges matter more than the picture.** In the Four Seasons home page, three readings of the same
  text put three different archetypes first. The dot-and-range chart shows that. The rose alone
  would not.
- **Recommended chart order:** Innocent, Explorer, Sage, Hero, Rebel, Magician, Everyman, Lover,
  Jester, Caregiver, Creator, Ruler. The same twelve as the fixed list, grouped by motivation. The
  fixed decision list itself is not changed.
- [`explorer.html`](explorer.html) is one self-contained page: pick a brand and a chart, with a
  table of the numbers under each. Opened in headless Chrome with no console errors.

Rebuild everything: `python3 build.py` (standard library only; every SVG is parsed as XML before it
is saved).

## The data issue, stated once

| | Independent scores | Shares |
|---|---|---|
| What it is | Twelve separate 0 to 100 scores, one per archetype. The fixed decision. | Each score divided by the sum of the twelve, times 100. They add to 100. |
| What it can say | "Strong on Ruler (64) and on Caregiver (52)." "Weak on everything." | "23% Ruler, 19% Caregiver." "Of the top two, 55 to 45." |
| What it cannot say | "80% this, 20% that." Scores do not add to anything. | How strong the signal is. Halve all twelve scores and the shares do not move. |
| Drawn as | Dots on a 0 to 100 scale (charts g, h) | Rose, waffle, stacked bands, ternary, heatmap (charts a to f) |

Two more things follow from Aitchison's work on compositional data (parts that sum to a constant
live on a simplex, and ordinary statistics on them mislead):

1. When one share goes up, the others must go down, even if their scores did not change. A rising
   band in the stacked chart can mean "more Explorer" or "less of everything else".
2. Shares depend on what is in the sum. "Of the top two alone, 55 to 45" and "23% and 19% of the
   whole blend" are both true of the same text. Always say which whole.

The range bars on share charts are each score's lowest and highest reading, divided by the sum of
the twelve middle scores. That is an approximation, kept simple so it can be drawn from
`readings.jsonl`, which stores the low and high score per archetype but not each full reading.

## Research

What was opened and read is linked. What could not be opened is listed under
[What was not verified](#what-was-not-verified).

### Parts of a whole

- **Polar area chart (Nightingale rose, "coxcomb").** Florence Nightingale published her "Diagram
  of the causes of mortality in the army in the East" in 1858, with help from the statistician
  William Farr. Guerry had used the form in 1829. Sectors have equal angles and the radius is the
  square root of the value, so area carries the number.
  ([Wikipedia: Florence Nightingale](https://en.wikipedia.org/wiki/Florence_Nightingale),
  [Wikipedia: Pie chart](https://en.wikipedia.org/wiki/Pie_chart),
  [Plus magazine](https://plus.maths.org/content/florence-nightingale-compassionate-statistician))
  One source says her own wedges were plotted to the radius, which overstates the outer areas
  ([Eye magazine](https://www.eyemagazine.com/feature/article/lady-with-the-diagram)); the sources
  disagree. The lesson for us is the same either way: say which one you encode. Ours is area.
- **Why area is a weak carrier.** Cleveland and McGill (1984) ranked what people judge best:
  position on a common scale, then position on separate scales, then length, direction and angle,
  then area, then volume, then shading and color saturation.
  ([Cornell course slides](https://info3312.infosci.cornell.edu/slides/04-graphical-perception.html),
  [Wikipedia: Graphical perception](https://en.wikipedia.org/wiki/Graphical_perception)) Heer and
  Bostock (2010) repeated this kind of study with crowd workers
  ([Stanford](https://hci.stanford.edu/publications/paper.php?id=142)). So a rose is good for
  shape and bad for reading a value. That is why chart h exists.
- **Pie charts.** Skau and Kosara (2016) found angle is the least important cue in a pie; arc
  length and area do the work
  ([paper](https://media.eagereyes.org/papers/2016/Skau-EuroVis-2016.pdf),
  [summary](https://eagereyes.org/blog/2016/an-illustrated-tour-of-the-pie-chart-study-results)).
  Twelve slices are too many for a pie in any case.
- **Radar (spider) charts.** Stephen Few (2005): harder to read than bars; no clear start or
  reading direction; the shape appeals whatever the numbers
  ([Perceptual Edge](https://www.perceptualedge.com/articles/dmreview/radar_graphs.pdf)). Changing
  the order of the axes changes the shape, and the filled area grows with the square of the values
  ([Wikipedia: Radar chart](https://en.wikipedia.org/wiki/Radar_chart)). The project's first-pass
  wheel is a radar chart. The rose keeps the wheel look and drops the joined outline, so no shape is
  made by the order alone.
- **Waffle and unit charts.** A 10 by 10 grid where each cell is 1%; small parts are easier to see
  than in a pie ([Wikipedia: Pie chart](https://en.wikipedia.org/wiki/Pie_chart)). Neurath's
  Isotype (Vienna, 1925 to 1934) set the rule: show more by repeating a sign, not by enlarging it
  ([Wikipedia: Isotype](https://en.wikipedia.org/wiki/Isotype_(picture_language))).
- **Ternary plot.** The standard picture of a three-part composition, from the compositional-data
  field ([Wikipedia: Compositional data](https://en.wikipedia.org/wiki/Compositional_data)).

### Change over time

- **Small multiples.** Tufte, *Envisioning Information* (1990): the same small chart repeated on
  one scale, so the eye compares
  ([Wikipedia: Small multiple](https://en.wikipedia.org/wiki/Small_multiple)).
- **Stacked area and streamgraphs.** Havre and others, ThemeRiver (2002): a river whose width is
  theme strength
  ([PNNL](https://www.pnnl.gov/publications/themeriver-visualizing-thematic-changes-document-collections)).
  Byron and Wattenberg (2008): streamgraph layout, with a stated trade of legibility for looks
  ([author's page](https://leebyron.com/streamgraph/),
  [Wikipedia: Streamgraph](https://en.wikipedia.org/wiki/Streamgraph)). Our own reasoning, not a
  cited finding: in a stacked chart only the bottom band sits on a flat line, so only it can be
  read directly. We print the numbers in the bands for that reason.
- **Heatmaps.** A grid of shaded cells, in use for over a century (Wilkinson and Friendly, 2009,
  [paper](https://www.datavis.ca/papers/HeatmapHistory-tas.2009.pdf)).
- **Slope and bump charts.** Tufte's slopegraph (1983) compares two dates
  ([Tufte's notebook](https://www.edwardtufte.com/notebook/slopegraphs-for-comparing-gradients-slopegraph-theory-and-practice/)).
  A bump chart is a line chart of rank over time
  ([CDC](https://www.cdc.gov/cove/data-visualization-types/bump-chart.html)).
- **Horizon charts.** Folded, layered area charts that fit many series in little height (Heer, Kong
  and Agrawala, 2009, [UW](https://idl.uw.edu/papers/horizon);
  [Wikipedia: Horizon chart](https://en.wikipedia.org/wiki/Horizon_chart)). Not built: they pay
  off with long, dense series, and we have fewer than ten dates per brand.
- **Radial and spiral time.** Carlis and Konstan (1998) put time along a spiral so that periodic
  patterns line up ([record](https://sciweavers.org/node/170782)). The tests are not kind to
  radial layouts in general. Diehl, Beck and Burch (2010): Cartesian tends to beat radial,
  especially on speed ([paper](https://www.st.uni-trier.de/diehl/pubs/infovis10.pdf)). Waldner and
  others (2019): for daily patterns a straight bar chart was most accurate, fastest and preferred
  ([paper](https://ar5iv.arxiv.org/html/1907.13534)). Few allows a radar only for cyclical data
  such as hours of the day. Brand copy over years is not cyclical, so the radial time chart has no
  natural advantage here. It is built because it was asked for and because it matches the wheel.

### How others show a blend of traits

- **Big Five reports** use one bar per trait with a score and a percentile, not a wheel
  ([an example report](https://bigfive-test.com/result/58a70606a835c400c8b38e84)). Independent
  scores, common scale. This is chart h.
- **CliftonStrengths** has 34 themes in four named domains
  ([Gallup: themes](https://www.gallup.com/cliftonstrengths/en/253715/34-cliftonstrengths-themes.aspx),
  [Gallup: domains](https://www.gallup.com/cliftonstrengths/en/253736/cliftonstrengths-domains.aspx)).
  The idea to take: group many items into a few named families.
- **Flavor wheels.** Ann Noble's wine aroma wheel (UC Davis, 1984) runs from general terms at the
  centre to specific ones at the edge
  ([Wikipedia: Aroma wheel](https://en.wikipedia.org/wiki/Aroma_wheel)). The coffee taster's wheel
  was rebuilt in 2016 on the World Coffee Research lexicon
  ([WCR](https://worldcoffeeresearch.org/resources/sensory-lexicon)). The idea to take: families
  share a region of the wheel.
- **Mark and Pearson (2001)** put the twelve archetypes in four motivation groups
  ([a summary](https://yukaichou.com/gamification-analysis/brand-archetypes-jung-mark-pearson-twelve-personas/)).
  Ten of the published wheels in
  [`../expert-mappings/motivation-groups.csv`](../expert-mappings/motivation-groups.csv) use the
  same four sets of three.

## Recommendation table

| The viewer asks | Best chart | Why | What it gets wrong |
|---|---|---|---|
| What is this text's blend, at a glance? | **a. Rose** | Keeps the wheel people expect. Fixed places. Area is the share. First and second named. | Area is judged roughly. Small sectors vanish. Says nothing about strength without the bar beside it. |
| Is it "80/20", or in thirds? | **f1. Waffle** | Squares are counted, not judged. Reads aloud as a sentence. | Rounds to whole squares. The two-way version drops ten archetypes, so it must say so. |
| How sure is this result? | **h. Dots and ranges** | Position on one scale, the easiest judgment. Shows the spread of three readings. No scaling. | Less striking. Does not say "blend" by itself. |
| How has the brand's blend moved over time? | **b. Row of small roses** | One rose per text, same scale, dates on top. Shape change is easy to spot. | Hard to follow one small archetype across panels. Six to twelve panels at most. |
| Exactly which archetype rose or fell, and by how much? | **c. Plain grid (heatmap) with numbers** | Every value is printed. Columns line up. | No picture of the whole. Shade alone is a weak carrier, so the numbers must stay. |
| How did the top few trade places in share? | **d. Stacked shares + signal strip** | Shows the whole adding to 100, and strength above it. | Only the bottom band has a flat base. A band can rise because others fell. Bands between dates are drawn, not measured. |
| Who led, and when did the lead change? | **e. Bump chart** | Rank is simple. Crossings are the story. | Hides size. Rank 1 by one point looks the same as rank 1 by forty. Low ranks jitter on noise. |
| Among its three main archetypes, where does each text sit? | **f2. Ternary plot** | The true picture of "in thirds". A path shows drift. | Only three archetypes. Needs the "covers N% of the blend" note. Unfamiliar to most readers. |
| Does the brand sound different on different pages? | **g. Genre rows with dots and ranges** | One row per kind of copy, twelve small scales, ranges shown. | Dense. Needs a wide screen. |
| Does it look like our wheel and show time in one mark? | **c. Radial time** | One compact mark. Matches the wheel. | Outer rings are longer, so later texts look heavier. Slower and less accurate than the grid in published tests of radial layouts. |

The starting set for the product: **a** on the result screen with **h** one click away, **f1** for
the plain-words line, and **b** plus the plain grid for tracking over time.

## The charts

Each chart states its data in a caption inside the image.

### a. One text as a rose

![Rose chart of one text](svg/a-rose-one-text.svg)

- **Shows:** the Four Seasons home page (Assignment 6B, three readings). Ruler 23%, Caregiver 19%,
  the other ten 58%. Black bars are the range across the three readings.
- **Use it:** as the main picture of one result.
- **Failure mode:** it looks more certain than it is. Here the label is Confused, and the Lover
  range runs from under 11% to over 22%. Pair it with chart h. Shares of 1 to 3% are near
  invisible; the labels carry them.

The three labels as three roses, on one scale, from real Assignment 4 results:

![Single, Mixed and Confused as roses](svg/a2-rose-three-labels.svg)

### b. The blend over time: one rose per text

![NASA over time, small roses](svg/b-rose-over-time-nasa.svg)

![Nike over time, small roses](svg/b-rose-over-time-nike.svg)

- **Shows:** each dated text for the brand as its own small rose. Same sectors, same share scale.
  Under each: first and second with shares, and the signal bar.
- **Use it:** to answer the request directly, the percent of each archetype in actual text over
  time.
- **Failure mode:** red and blue mark *that text's* first and second, so the colors move when the
  lead changes. That is the point, and it can confuse. The dated texts are archived pages of
  different kinds (home page, about page), so some change is change of page type, not of brand.

### c. Radial time chart, with the plain grid beside it

![NASA radial time and heatmap](svg/c-radial-time-nasa.svg)

![Nike radial time and heatmap](svg/c-radial-time-nike.svg)

- **Shows:** left, rings are texts (oldest inside) and sectors are archetypes; shade is share.
  Right, the same numbers as rows and columns with each value printed. Solid outline marks the
  first archetype of a text, dashed the second.
- **Use it:** the grid for any real reading. The radial version for a poster or a cover image.
- **Failure mode:** the outer ring has several times the ink of the inner ring for the same
  values. Shade is the weakest thing to judge. A gap at the top holds the ring numbers, so sectors
  are 28 degrees wide, not 30.

### d. Stacked shares with a signal strip

![NASA stacked shares](svg/d-stacked-shares-nasa.svg)

![Nike stacked shares](svg/d-stacked-shares-nike.svg)

- **Shows:** the three largest archetypes by mean share as named bands, the other nine as one pale
  band. Above, a black bar per text for its top score, with the line at 50.
- **Use it:** to show the whole and its strength together.
Also built for Apple: [roses](svg/b-rose-over-time-apple.svg), [radial and grid](svg/c-radial-time-apple.svg),
[stacked](svg/d-stacked-shares-apple.svg), [bump](svg/e-bump-rank-apple.svg).

- **Failure mode:** see the table. The bands between dates are straight lines between a handful of
  texts, years apart. In `explorer.html` the same data is drawn as separate bars, which claims
  less.

### e. Bump chart of rank

![NASA rank over time](svg/e-bump-rank-nasa.svg)

![Nike rank over time](svg/e-bump-rank-nike.svg)

- **Shows:** rank 1 to 12 at each text. The three largest by mean share are drawn solid, dashed and
  dotted, and named at both ends.
- **Use it:** to tell the story of who led.
- **Failure mode:** ranks 6 to 12 are often a point or two apart, inside the reading-to-reading
  range, so their crossings mean nothing. Texts are evenly spaced, not placed by date.

### f. Blend recipes: waffle and ternary

![Waffle chart](svg/f1-waffle.svg)

- **Shows:** left, 100 squares for the whole blend. Right, 100 squares for the top two only:
  "53% Caregiver, 47% Ruler".
- **Use it:** whenever a sentence like "20% this, 80% that" will be said aloud.
- **Failure mode:** the right-hand waffle is easy to quote without its condition ("of the top two
  alone"). This is the Assignment 4 run of the same Four Seasons page as chart a. Assignment 6B
  read it again and ranked Ruler first. Two runs, two orders: one more reason to show ranges.

![NASA ternary plot](svg/f2-ternary-nasa.svg)

- **Shows:** each text as a dot among the brand's three strongest archetypes. For dated texts a
  line joins them in order. The list gives the three-way split and how much of the whole blend
  those three cover.
- **Use it:** for "in thirds", and for drift between three poles.
- **Failure mode:** the other nine archetypes are gone. A text covering 45% of its blend sits on
  the same triangle as one covering 66%. Also built for
  [Nike](svg/f2-ternary-nike.svg), [Apple](svg/f2-ternary-apple.svg) and
  [Dove](svg/f2-ternary-dove.svg).

### g. One brand in different kinds of copy

![NASA by genre](svg/g-by-genre-nasa.svg)

- **Shows:** one row per kind of copy, twelve small 0 to 100 scales. Dot is the middle reading,
  black bar the range. Independent scores, not shares.
- **Use it:** to see where a brand's voice shifts by channel.
- **Failure mode:** many small marks; it is a table with pictures in it. Also built for
  [Nike](svg/g-by-genre-nike.svg), [Apple](svg/g-by-genre-apple.svg) and
  [Dove](svg/g-by-genre-dove.svg).

### h. Uncertainty first: twelve scores with ranges

![Dot and range chart](svg/h-dot-range.svg)

- **Shows:** the same text as chart a. The three readings put Caregiver, Lover and Ruler first in
  turn. Four archetypes have a range of 15 points or more.
- **Use it:** next to every pretty chart, and alone when a decision rides on the result.
- **Failure mode:** three readings give a range, not an error bar. More readings would widen it.

## One fixed order for charts

**Recommended chart order, clockwise from the top:**

| Quarter | Motivation group | Archetypes |
|---|---|---|
| Top right | Independence | Innocent, Explorer, Sage |
| Bottom right | Mastery | Hero, Rebel, Magician |
| Bottom left | Belonging | Everyman, Lover, Jester |
| Top left | Stability | Caregiver, Creator, Ruler |

![Fixed list order against grouped order](svg/i-order-comparison.svg)

- **Why.** Each group fills one quarter. A blend of neighbors (Hero and Magician) reads as a lean
  toward one motivation. A blend across the circle (Explorer and Lover) reads as a split. Ten of
  the published wheels in `motivation-groups.csv` use these four sets.
- **What changes against the fixed list.** The fixed list is Innocent, Everyman, Hero, Rebel,
  Explorer, Sage, Magician, Lover, Jester, Caregiver, Creator, Ruler. Six keep their slot
  (Innocent, Lover, Jester, Caregiver, Creator, Ruler). Six move: Explorer and Sage move up beside
  Innocent, Hero and Rebel and Magician close up, and Everyman moves down beside Lover and Jester.
  Inside each group the fixed list's own order is kept, and the wheel still starts at Innocent and
  ends at Ruler.
- **Which quarters face each other.** Independence faces Belonging, and Mastery faces Stability.
  This follows the two axes usually credited to Mark and Pearson; that attribution was not checked
  against the book.
- **What does not change.** The fixed decision list, data files, prompts and tables elsewhere keep
  the list order. This is an order for drawing only. The group names are the ones the project docs
  already use.
- **The rule that matters more than the order:** never re-sort by score, so one shape always means
  one thing. The waffle is the one exception (largest first), because it is counted, not located.

## Accessibility

- **Never color alone.** First and second carry the words "1st" and "2nd" on every chart. Where
  they are marks, they also differ in form: round dot against square, solid outline against dashed,
  solid line against dashed against dotted, plain square against a square with a diagonal.
  Deep Red and Ink Blue are almost the same lightness (1.05 : 1 against each other), so they cannot
  be told apart in gray. The form and the label do that job.
- **Twelve archetypes are never twelve colors.** Identity is position plus a text label. The other
  ten are Graphite.
- **Text alternative.** Each SVG has a `<title>` and a `<desc>` with its caption. Every chart in
  `explorer.html` has a real HTML table of the same numbers under it, with row and column headers.
- **Keyboard.** `explorer.html` uses native selects and buttons, a visible focus ring, a live
  status line that says what is shown, and a scrollable table region that takes focus.
- **Type.** Source Serif 4 for titles and Inter for the rest. Source Serif 4 is not installed on
  this machine, so the renders checked here show the fallback (Georgia). The stack is
  `'Source Serif 4', 'Source Serif Pro', Georgia, 'Times New Roman', serif` and
  `Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif`. Smallest text is 10.5 px at the drawn
  size (9 px for the 0 and 100 scale ends in chart g).

Contrast, computed with the WCAG formula. WCAG 2.2 asks 4.5 : 1 for text and 3 : 1 for graphical
objects, and says color must not be the only carrier
([W3C](https://www.w3.org/TR/WCAG22/)).

| Pair | Ratio | Used for | Passes |
|---|---|---|---|
| Ink on Paper | 15.95 : 1 | Text, range bars | Text |
| Deep Red on Paper | 8.53 : 1 | "1st" labels, first sector | Text |
| Ink Blue on Paper | 8.11 : 1 | "2nd" labels, second sector | Text |
| Stone on Paper | 6.39 : 1 | Captions, notes | Text |
| Graphite on Paper | 3.36 : 1 | The other ten sectors, thin lines | Graphics only; never text |
| Paper on Deep Red / Ink Blue / Stone | 8.53 / 8.11 / 6.39 : 1 | Numbers inside bands | Text |
| Rule on Paper | 1.36 : 1 | Grid lines, the "Other" band | Decoration; nothing depends on it |
| Deep Red against Graphite | 2.54 : 1 | Neighboring sectors | Below 3 : 1, so a Paper gap separates sectors |
| Ink Blue against Graphite | 2.41 : 1 | Neighboring sectors | Same |
| Ink on Deep Red | 1.87 : 1 | Range bar over a red sector | Fails alone, so each bar has a Paper outline |

## What is real and what is illustrative

| Chart | Data | From |
|---|---|---|
| a, h | Real | Assignment 6B, `logs/handoffs/four-seasons--home_page--1.json`, three readings |
| a2, f1, order comparison | Real | Assignment 4, `outputs/handoffs/`, twelve texts each read three times |
| b, c, d, e | Real | `readings.jsonl`: dated texts for NASA, Nike and Apple, mostly archived pages. The count per brand at the last build is in [`data-status.md`](data-status.md). |
| f2, g | Real | `readings.jsonl`: NASA, Nike, Apple, Dove |
| `explorer.html` | Real | All of the above |
| Fallback sample | Made up | Built into `build.py`; used only if no brand has three dated texts; watermarked |

Limits of the real data: one model, three readings per text, short excerpts (about 100 to 150
words), a handful of dates per brand, and dated texts that mix page types. The charts show what the
tool said about these texts. They are not a finding about NASA or Nike. Reference labels elsewhere
in the project are Nina's reading of a brand as a whole and are not drawn here.

## What was not verified

- Cleveland and McGill (1984): the JSTOR page would not load. The ranking is taken from course
  slides and Wikipedia, not from the paper.
- Whether Nightingale's own wedges encode by area or radius: sources disagree. Lalanne's date
  also differs between pages (1830 or 1843), so he is left out.
- Tufte's chapter number for small multiples; the claim is from Wikipedia's citation of page 67.
- Pearson's paper on spurious correlation: pages give 1896 or 1897. Not cited above for that
  reason.
- "Only the bottom band of a stacked chart can be read directly" is our reasoning. No opened page
  states it. One opened page reports a 2016 study that found streamgraphs easier than stacked area
  for some comparisons.
- The link between bump charts and the Cambridge rowing "bumps": no opened page says so.
- Weber, Alexa and Müller (2001) on spirals, and Burch and Weiskopf (2014) on radial diagrams:
  known only as citations inside Waldner and others.
- CliftonStrengths ranking 1 to 34 and its domain colors; "neighbors are related" on flavor
  wheels; the 2016 coffee wheel date (third-party page only).
- Mark and Pearson's four groups are from a secondary summary, and the two opposing axes are from
  memory. The book was not opened.
- Source Serif 4 was not seen rendered.
- `explorer.html` was opened in headless Chrome and screenshots were checked. It was not tested
  with a screen reader or on a phone.

## Files

| File | What |
|---|---|
| [`build.py`](build.py) | The one generator. Reads project data, writes everything below. |
| [`svg/`](svg/) | The charts. Editable shapes and text when dragged into Figma. |
| [`explorer.html`](explorer.html) | Interactive page, data embedded, no network requests. |
| [`data-status.md`](data-status.md) | What data the last build found and used. |
