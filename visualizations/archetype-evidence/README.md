# Brand archetype blends: Nike and NASA evidence pilot

December 1, 2026 · Research prototype · Text only · One annotator

**Nike's Hero label fits the campaign passages better than its design copy. NASA's Explorer label fits the mission passages better than its Earth science reporting.** The expert examples are useful hypotheses. The text gives us a way to see where they apply and where they do not.

![Three charts comparing 36 selected Nike and NASA passages: stacked bars, heatmap and polar-area roses. Counts and interpretation follow.](pilot-views.svg)

## What the text says

| Organization / period | Primary label counts, out of nine selected passages | Readout |
|---|---|---|
| Nike 2024 | Creator 4, Hero 3, Lover 1, Unclear 1 | The winning campaign stresses effort and victory. The Nike Jam and Jacquemus pieces spend more time on design and style. |
| Nike 2025 | Hero 5, Creator 2, Rebel 1, Everyman 1 | The campaigns frame trying and winning as acts of courage; one passage pushes back on gender expectations. The Breaking4 kit foregrounds making new equipment. |
| NASA 2024 | Sage 3, Explorer 2, Creator 2, Caregiver 1, Unclear 1 | Europa supplies a discovery narrative. Temperature analysis and the X-59 rollout supply other motives. |
| NASA 2025 | Sage 4, Explorer 2, Creator 2, Hero 1 | The Blue Ghost release frames exploration, the temperature release explains evidence, and the X-59 article includes the pilot's execution of a difficult first flight. |

**The split by genre is more informative than the difference by year.** Hero leads 7 of 12 sampled Nike campaign passages, while Creator leads 5 of 6 product/design passages. Explorer leads 4 of 6 sampled NASA mission passages, while Sage leads 5 of 6 science-findings passages. The NASA engineering sample is Creator 3, Sage 2 and Hero 1 out of 6. These are counts in the hand-selected sample, not measurable shifts across either publisher's total output.

### Where the reference labels came from

- **Nike → Hero:** [Jung AI's strategy reference](../../docs/archetype-system.md) uses it. A [Business Horizons analysis](https://doi.org/10.1016/j.bushor.2022.11.001) discusses Hero alongside other roles such as Activist and Provocateur. Its role vocabulary and visual encoding differ from this pilot's. Don't translate that map into numerical Jung AI shares.
- **NASA → Explorer:** [March Branding](https://marchbranding.com/wp-content/uploads/2024/10/What-Are-Brand-Archetypes-by-March-Branding-Web.pdf#page=15) and [Huebner Integrated Marketing](https://www.huebnermarketing.com/brand-archetypes-guide-brands-that-yearn-for-paradise/) list it as an example. I found no published corpus or numeric mix behind those examples. They are not NASA's own stated archetype or independently verified agreement.
- **Existing Jung AI contrast:** Its [saved Nike website reading](../../assignments/04-scale-and-intelligence/outputs/handoffs/s50-nike.json) ranks Explorer 40, Creator 36 and Hero 32, with low confidence for the two leaders. The text is holiday retail and outdoor-product copy, not a campaign. These are independent rubric scores from one saved run, not percentages or a replication of this pilot.

## How this was coded

I selected 12 public English-language pages from the organizations and marked three distinct passages per page. Each year contains two Nike campaign pages and one design page, and one NASA mission, one science-findings and one engineering page. The themes are intentionally varied, not randomly sampled. Channel, campaign and season may still differ, even within a genre. The year follows each source's date field, not the year of the data or event it covers. I used the text on the official pages as accessible at review, not archived originals or any linked video.

I assigned one primary narrative motive per passage, with an alternate when the evidence supported it and **Unclear** for copy without a clear motive. For example: overcoming a hard challenge = Hero; challenging a norm = Rebel; going into unfamiliar territory = Explorer; explaining evidence or how we know something = Sage; designing or making an artifact = Creator. A subject word such as 'space', 'sport' or 'innovation' is not enough. The annotations describe how the written passage frames the action, not the publisher's identity or audience perception. This was one unblinded coding pass: no independent agreement, probability sample or inferential analysis. Evidence paraphrases are accompanied by source links and within-page locators.

**What 20% / 80% means:** 2 of 10 eligible passages had one primary label and 8 had the other. It does not mean 20% of the words or an 80% model confidence. Every eligible passage, including Unclear, belongs in the denominator once. For overlap, show a separate “archetype present” rate where multiple labels per passage are permitted and totals can exceed 100%. Keep the existing 12 independent alignment scores as a separate profile; normalizing those scores would not measure prevalence and could make weak-signal copy look decisive.

## Visualization choices for Jung AI

| View | When to use it | Readout to put under the chart |
|---|---|---|
| **100% stacked composition bars** | Default for a single snapshot, several channels, or a few periods. Keep segment order stable in comparisons. Direct-label the larger segments and show the complete counts in a table. | “Campaign copy leans Hero; product/design leans Creator.” |
| **Heatmap or small-multiple lines** | Default for time. Use one row per archetype and one column per week/month, or a line per selected archetype on matching scales, annotated with campaign dates and sample sizes. Break lines at missing periods. | “Check whether a change persists within a channel before calling it a shift.” |
| **Nightingale-style roses** | A secondary storytelling view. Either fix archetype angles and draw one rose per period (shown here), or fix calendar positions around one ring per archetype for seasonality. Use common scales; label a missing sample differently from a measured zero. For fixed angles, radius must scale with the square root of share to make wedge area proportional. | “The roses show the same mix as the bars, by period.” |
| **Evidence strip and passage list** | Clicking a segment shows the source pages, exact passage locators, alternative readings and excluded or unclear cases. Keep page dates and genres visible. | “Here is what earns the Hero label.” |

The supplied logo wheels suggest a useful **taxonomy key**: fixed positions let readers learn the categories. Keep that separate from the frequency view. The supplied archetype cards suggest an **evidence card** with the archetype name, cue, context and source; their color swatches are visual styling, not observations. [Nightingale's historical polar-area example](https://www.rct.uk/collection/1075240/notes-on-matters-affecting-the-health-efficiency-and-hospital-administration-of-the-british-army) motivates the radial option. [Cleveland and McGill's graphical-perception experiment](https://www.sciencedirect.com/science/article/pii/S0020737386800190) supports making aligned comparisons available alongside area encodings.

## Next collection and checks

1. Freeze a source roster and quarterly date windows before rating any text. Use official archives by channel and genre; capture eligible item counts, dates, stable identifiers and provenance. Include a seeded sample when a window is too large. Keep current retail pages, campaign releases and institutional articles separate; don't treat snapshot fetch dates as original dates.
2. Deduplicate reposts and boilerplate, predefine the passage split and minimum usable coverage, and keep first-party text separate from customer or audience response. Preserve the corpus and annotation version; flag sparse channels and distinguish no data from zero matches.
3. Hide expert labels and obvious publisher metadata during two independent coding passes where possible. Measure agreement, adjudicate disagreements with passage evidence, and test sensitivity to channel weighting, alternate labels, boilerplate and one dominant campaign. For representative sampling, quantify uncertainty by resampling documents or campaigns, not their correlated paragraphs as independent units.
4. Report both sample-weighted and fixed-channel comparisons when the question is change. A higher overall Hero share could simply mean more campaign announcements. Compare actual work to the stated intended mix only when the organization supplied an intent; third-party mappings remain reference hypotheses.

## Files

- [Source registry](sources.tsv) · [36 coded passages with evidence and alternates](evidence.tsv) · [External/reference mappings](expert-mappings.tsv)
- [Period counts and shares for all twelve plus Unclear](mix-by-period.tsv) · [Prototype SVG](pilot-views.svg)
- Reproduce the counts and SVG: `python3 visualizations/archetype-evidence/make_pilot.py` from the repository root. The drawing is an SVG that can be imported into Figma. No Figma board was created or edited.
