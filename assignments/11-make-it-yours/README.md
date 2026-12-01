# Assignment 11: Make It Yours, worked for Jung AI

**Summary.** This is Path B: the Madison tool as a startup brand. The Assignment 8 identity was
audited by rendering it and looking at it, and by opening seven competitor home pages on
30 November 2026. It fails three of the four tests: the wheel reads as a loading spinner, and a
direct competitor (Markup AI) already wears off-white, a serif headline and one red. Three new
directions are drawn. The one recommended is **Twelve cells**: a grid of twelve fixed squares taken
from Nina's own home-page layout, in the parent site's obsidian, blood red and warm clay, with
Oswald, Inter and JetBrains Mono. Every text pair passes WCAG AA; the lowest in the revision is
5.62 : 1. **The choice is the team's; this is a recommendation.** The taste inventory, a multi-day
friction log, feedback and the Figma board are **NOT DONE: needs a person**, and each is prepared.

```
python3 build.py          # draws every SVG, writes both contrast reports, checks each SVG parses as XML
python3 baseline/run.py   # NOT needed: it would replace the saved AI baseline with a new answer
```

| Board section (the brief's labels) | Files |
|---|---|
| [Audit](#component-1-distinctiveness-audit-5-points) | [`audit/`](audit/) |
| [Taste](#component-2-personal-taste-inventory-10-points) | this page (a worksheet to fill in) |
| [Directions](#component-3-three-new-directions-10-points) | [`baseline/`](baseline/), [`directions/`](directions/) |
| [Revised identity](#component-4-revised-identity-10-points) | [`revised/`](revised/) |
| [Friction log](#component-5-friction-log-10-points) | [`friction-log.md`](friction-log.md) |
| [Rollout](#component-6-rollout-plan-5-points) | [`rollout/`](rollout/) |

Drag any SVG onto a Figma or FigJam canvas and it arrives as editable shapes and text. The strategy
and the wireframes are Nina's. The strategy is not changed here: the UVP, the pillars and the
position from [Assignment 7](../07-brand-strategy-and-naming/README.md) stand as written.

**One note on the numbers.** Every result drawn in this folder uses **real output**: run
`s50-lonely-planet-rep2` from the [Assignment 4](../04-scale-and-intelligence/) batch (44 words of a
travel guide's home page; Explorer 68, Sage 62, label Mixed). `build.py` reads the scores from that
run's file. They are real and **not calibrated**.

---

## Component 1: Distinctiveness audit (5 points)

**How it was done.** Nine Assignment 8, 9 and 10 SVGs were rendered to PNG and looked at. Seven
competitor home pages and the Humanitarians AI project page were opened in a browser on
30 November 2026, at 800 px wide, top of the page only. Each page's typefaces and colors were read
from its computed styles; a few values behind a gradient or a photo were judged by eye and are
starred. No account was made and no tool was tried. Classmates' work was **not seen**; what the
class did is known only from the brief.

### The four tests

| Test | Result | What was found |
|---|---|---|
| **Cover test.** Hide the name. Is it still Jung AI's? | **Fails** | At 48 px and under the mark is twelve even strokes with round ends: a loading spinner. Assignment 8 named this risk and left it untested. With the wordmark gone, off-white, a serif and one red say "a careful publisher," not Jung AI. |
| **Swap test.** Put another name on it. Does it still work? | **Fails, by design** | Assignment 8 counted "it survives a name change" as a strength. That is the swap test failing. The wheel, palette and page would serve any product that sorts things into twelve. The brief says fourteen of sixteen classmates led with the Sage, most in dark ink on off-white with one accent. That sentence describes the Assignment 8 identity exactly. |
| **Category test.** What do competitors use, and what did we use too? | **Fails on color and type** | See the chart and table below. Markup AI: off-white `#F8F8F2`, a serif headline, a red button. Jasper and Storywell also set headlines in a serif. 16Personalities and the parent site set body text in Inter. |
| **Ownable test.** Name one asset only Jung AI uses. | **None proven** | The claim was the wheel with two long spokes: Jung AI's own blend, Sage and Caregiver. Looking at it, the claim does not survive small sizes. And the blend has never been measured: Jung AI's own copy has not been run through Jung AI. So there is no asset that is both visible and true yet. |

![The Assignment 8 wheel at five sizes](audit/cover-test-wheel-sizes.svg)

![Nine home pages compared](audit/category-test.svg)

### Category test, in full

| Site (opened 30 Nov 2026) | Symbol | Ground, headline, button | Typefaces | Picture at the top |
|---|---|---|---|---|
| [Markup AI](https://markup.ai/) | A red "m" in a rounded shape, with a wordmark | Off-white `#F8F8F2`, near-black `#333332`, red `#EF4540` | Martina Plantijn (serif) headline, National 2 body | None |
| [Jasper](https://www.jasper.ai/) | Lowercase wordmark | Pale blue (by eye), navy `#00063D`, navy | Feature (serif) headline, ABC ROM body | None |
| [Writer](https://writer.com/) | Capital wordmark | Black (by eye), white, violet `#5551FF` | Poppins | A nebula photograph |
| [Branding5](https://www.branding5.com/) | Capital wordmark | White, near-black `#0A0A0A`, near-black | Mona Sans | None |
| [Storywell, the PMAI](https://www.storywell.com/) | An illustrated crown, with a wordmark | White; white headline on a photo | Georgia (serif) headline, Calibri body | A waterfall photograph |
| [Crystal](https://www.crystalknows.com/) | Wordmark with a small round icon (too small in the screenshot to describe) | Near-black `#0B1219`, white, blue (by eye) | Plus Jakarta Sans | A night sky with an aurora |
| [16Personalities](https://www.16personalities.com/) | A cluster of colored dots, with a wordmark | Pale blue-gray (by eye), slate `#343C4B`, purple (by eye) | Red Hat Display headline, **Inter** body | Flat cartoon characters |
| [Humanitarians AI, the parent](https://www.humanitarians.ai/jung-ai) | Wordmark | White, `#1C1C1C`, blood red `#7A0000` | **Inter** throughout | None |

**What Jung AI's Assignment 8 identity shares with the category:** an off-white ground with one
red (Markup AI); a serif headline (Markup AI, Jasper, Storywell); Inter (16Personalities, the
parent site). **What it does not share:** no photograph, no gradient, no cartoon. Not checked:
BrandType, the "Brand Archetype Analyzer GPT," How to Fascinate, Resume Worded and Taplio.

### Which choices came from a tool's first suggestion

Assignment 8 was made by an AI assistant with a script, so the honest list is long.

| Choice in Assignment 8 | Whose decision |
|---|---|
| Near-black, off-white and deep red as the scheme | **Nina's.** It is the scheme of her wireframes. |
| The Sage tone | **The creative brief's**, on the strategy board. |
| The exact hex values | The assistant's first proposal. Assignment 8 says Nina's values were not read. |
| Ink Blue as the second color | The assistant's addition, reasoned from the charts. |
| Source Serif 4 | The assistant's pick, because the course book names it for Sage brands. |
| Inter | The assistant's pick, because the project's charts already used it. |
| All five logo concepts, and the choice of the wheel | Generated and chosen inside the worked example. Assignment 8 marks a person's own decision as not done. |
| The mood board | A specification written by the assistant. The ten images were never chosen. |

One more thing only looking showed: Source Serif 4 is not installed on the machine that made
Assignments 8 to 10. Every render there shows a fallback serif. The identity has not been seen in
its own typeface.

---

## Component 2: Personal taste inventory (10 points)

**NOT DONE: needs a person.** This component is about a real person's taste. Jung AI is a team
project, so the taste that should shape it belongs to its people: **Nina**, who made the strategy
and the wireframes, and **Nik Bear Brown**, who leads the project. An assistant cannot know what
they love, and nothing is invented here. What follows is the worksheet for them, then, separately,
the signals that are evidenced in the project's own material.

### The worksheet (to fill in)

| | What I think the market wants *(filled in from Assignment 8)* | What I actually love *(Nina)* | What I actually love *(Nik Bear Brown)* |
|---|---|---|---|
| **Archetype** | The Sage, with a Caregiver's manner | Your true archetype, with friends, not in an interview: ________ | ________ |
| **Colors** | Ink `#1C1C1C`, Paper `#FAF7F2`, Deep Red `#8C1D18`, Ink Blue `#1F4E79` | Colors you choose for yourself: clothes, your room, places you love: ________ | ________ |
| **Type** | Source Serif 4 and Inter | Lettering you stop to look at: signs, book covers, record sleeves: ________ | ________ |
| **Art and visual style** | "A reference book that someone has written in." Diagrams, no stock AI imagery | Artists, films, games, album covers, architecture, street art, textiles, anime: ________ | ________ |
| **Passions** | Not asked in Assignment 8 | What you do when nobody is grading you: ________ | ________ |
| **Where you come from** | Not asked in Assignment 8 | Places, languages, family and rituals that shaped you: ________ | ________ |

**Five examples of your own** (photos you took, things you own, art you love; no Pinterest boards,
no AI images):

| # | What it is | Why it is yours | Whose |
|---|---|---|---|
| 1 | ________ | ________ | ________ |
| 2 | ________ | ________ | ________ |
| 3 | ________ | ________ | ________ |
| 4 | ________ | ________ | ________ |
| 5 | ________ | ________ | ________ |

**The paragraph** (where the two columns overlap, where they fight, and which true taste could make
the brand distinctive and still credible to brand teams and to people writing about themselves):
**NOT DONE: needs a person.**

Three questions that would test the recommendation below against real taste:

1. Does anything in your "love" column look like a grid, a ledger or a type case? If not, Twelve
   cells is the assistant's idea and not yours.
2. Is the blood red and clay of the parent site a color you would choose, or one you inherited?
3. Which of the three direction sheets would you be glad to see on your own laptop lid?

### Taste signals that are evidenced in the project's own material

Evidence only. These are choices someone on the project already made and that can be pointed to.
They are not anyone's stated preferences, and none is a substitute for the worksheet.

| Signal | Where it can be seen | Whose choice |
|---|---|---|
| The twelve archetypes laid out as a grid of cards, each with a motto | Home page, section 3, in [docs/wireframes.md](../../docs/wireframes.md) | Nina's wireframes |
| Phrases marked with a letter tag and an underline style, so meaning never rests on color | Tool screen 3a, same file | Nina's wireframes |
| Captions on, no autoplay, a transcript link beside the video | Home page hero, same file | Nina's wireframes |
| "Real people are never labeled with archetypes" | Archetype reference screen, same file | Nina's wireframes |
| A near-black, off-white and deep red scheme | Reported in [Assignment 8](../08-visual-identity-and-wireframes/README.md); her exact values were not read | Nina's wireframes |
| Three named colors: obsidian `#1B1B1B`, blood red `#7A0000`, warm clay `#A89068`, with dim gray `#4A4D4F` and mist `#797C7F` | The stylesheet of [humanitarians.ai](https://www.humanitarians.ai/jung-ai), read 30 November 2026. This assignment was told the palette is a brutalist, Le Monde walnut one; the hex values are what was confirmed | The Humanitarians AI site |
| Inter for everything, square-cornered red buttons | Same page, computed styles | The Humanitarians AI site |
| Evidence over flattery: "kindly but without flattery," "evidence, not a verdict" | [docs/creative-brief.md](../../docs/creative-brief.md) and the [fixed decisions](../README.md) | The creative brief |

Not counted as taste: the Assignment 8 logo concepts and mood board. A script made them.

---

## Component 3: Three new directions (10 points)

### The AI's first answer (the baseline)

One headless call was made with a plain request ([`baseline/prompt.md`](baseline/prompt.md)). Its
answer is saved unedited in [`baseline/ai-first-answer.md`](baseline/ai-first-answer.md). In short:
"The Analyst's Lens": a hairline circle with twelve ruled marks and an open center, teal `#3A6B7E`
and antique gold on a cool off-white, Cormorant Garamond with DM Sans, duotone archive photographs.

It is the Assignment 8 answer with the hue turned: a ring of twelve, an off-white page, a scholarly
serif, one cool accent. It also removes the one claim the old mark made. It was kept as the thing
not to hand in.

![The baseline and the three directions, marks only](directions/overview.svg)

**A limit to state plainly.** The brief asks that each direction draw on a true taste from
Component 2. That inventory is empty, so the directions draw on the **evidenced signals** above
instead. They are also three more answers from an AI, made in one sitting. The brief's advice to
step away and come back was not followed. A person's directions are **NOT DONE: needs a person.**

### Direction 1: Proof marks

![Direction 1: Proof marks](directions/direction-1-proof-marks.svg)

| | |
|---|---|
| **Borrowed from** | Copy editing, a field outside design: the marks an editor leaves on a proof. |
| **Draws on** | Nina's letter tags and underline styles on the result screen. |
| **Mark** | Two lines of copy, one phrase underlined solid (1st), one dashed (2nd). |
| **Palette** | Ink `#1B1B1B`, Galley `#F4F2EC`, Proof Red `#B0241C`, Margin Blue `#1D5A72`, Non-photo Blue `#A4DDED`, Pencil `#5A5A58` |
| **Type** | PT Serif with PT Mono |
| **Lowest text contrast** | Proof Red on Galley, 6.02 : 1 |

**Is it true to the brand?** It is the truest to what the product does: it shows the phrases
behind a score. It is not new enough. A serif on a pale page with a red mark is what Markup AI
looks like, and "markup" is that company's name. At 16 px the mark is a paragraph icon.

### Direction 2: The score

![Direction 2: The score](directions/direction-2-the-score.svg)

| | |
|---|---|
| **Borrowed from** | Music notation, a field outside design. The key thought is "know who your brand *sounds* like." |
| **Draws on** | The key thought, and the "phrase strip" idea in [docs/visualizations.md](../../docs/visualizations.md): where in the text each archetype speaks. |
| **Mark** | A register of twelve pitches with one long note and one shorter, broken note. |
| **Palette** | Obsidian `#1B1B1B`, Bone `#F1ECE2`, Vermilion `#E8654F`, Warm Clay `#A89068`, Staff `#8C8F92`, Stave Line `#3A3A3A` |
| **Type** | Montserrat, with EB Garamond Italic for small labels, the way a score marks tempo |
| **Lowest text contrast** | Vermilion on Obsidian, 5.25 : 1 |

**Is it true to the brand?** The roll is real evidence: each bar is one of the four signal phrases
the run found, placed at its word position on its archetype's line. But the look promises an audio
product, and Jung AI reads text. A dark page also leans toward the Magician, which Assignment 7
set aside. At 16 px the mark is two bars. One overlap with the baseline remains: a Garamond.

### Direction 3: Twelve cells

![Direction 3: Twelve cells](directions/direction-3-twelve-cells.svg)

| | |
|---|---|
| **Borrowed from** | Nina's home page. Her "Twelve archetypes" section is already four across and three down, in the fixed order. |
| **Draws on** | That grid; the parent site's three named colors; evidence over flattery (all twelve numbers are on the card, not only the winners). |
| **Mark** | Twelve cells. The 1st archetype's cell is solid. The 2nd's holds a smaller square. The other ten are outlines. |
| **Palette** | Obsidian `#1B1B1B`, White `#FFFFFF`, Blood Red `#7A0000`, Warm Clay `#A89068`, Walnut `#5C4520`, Dim Gray `#4A4D4F`, Mist `#797C7F`, Clay Wash `#F3EDE2` |
| **Type** | Oswald with JetBrains Mono |
| **Lowest text contrast** | Warm Clay on Obsidian, 5.62 : 1 |

**Is it true to the brand?** Yes in structure: position says which archetype, in the mark and in
the result, which is the project's own chart rule. Four columns can hold the four motivation groups
when they are assigned. The risks are real: heavy capitals can sound like a Ruler, a grid can read
as a calendar, and long text in a monospace face is tiring.

Contrast for every text pair in all three: [`directions/contrast.md`](directions/contrast.md).

---

## Component 4: Revised identity (10 points)

### The choice: Direction 3, Twelve cells

**This is a recommendation. The final choice is the team's: Nina's and Nik Bear Brown's.**

| Why this one | |
|---|---|
| It fixes the spinner | A grid cannot rotate. Nothing about it says "loading." |
| It fixes the swap test as far as a mark can | The two marked cells are a result. Another brand could not use the mark without scoring its own copy and moving them. |
| It leaves the category | None of the seven pages opened uses a grid mark or clay. (Branding5's wordmark is also in capitals.) Blood red `#7A0000` is far darker than Markup AI's `#EF4540`. |
| It comes from the team's own work | The grid is Nina's layout. Six of the eight colors are the parent site's. |
| It fixes a flaw the old palette had | Deep Red and Ink Blue were the same lightness (1.05 : 1). Blood Red and Warm Clay differ in lightness too (3.75 : 1), so 1st and 2nd can be told apart in gray. |
| It has room for the motivation groups | Four columns, four groups. The wheel could only put relatives side by side; the grid can give each group a column. |

**What stays fixed.** The name, still a working name pending attorney review
([Assignment 7](../07-brand-strategy-and-naming/README.md)); nothing is filed or printed on it.
The tone: the Sage, with a Caregiver's manner. The chart rule: position and a label say which
archetype, and color is only for emphasis. The fixed order of the twelve. The UVP, pillars and
position. The words on Nina's pages.

**What changed** (the brief asks for two of five; this changes four):

| | Assignment 8 | Revision |
|---|---|---|
| Archetype expression | Sage as a book: serif, paper, an editor's red pen | Sage as a ledger: a grid, plain numbers, all twelve on the page. Same archetype, different expression |
| Color palette | Ink, Paper, Deep Red, Ink Blue | Obsidian, White, Blood Red, Warm Clay, Walnut |
| Logo | Twelve-spoke wheel | Twelve cells |
| Typography | Source Serif 4, Inter | Oswald, Inter, JetBrains Mono |
| Imagery | Desks, paper, proofs | Grids found in the world (below) |

### Before and after

![Before and after](revised/before-and-after.svg)

Both sides show the same real scores. On the left, ten of the twelve archetypes are a small shape
near the center. On the right, every one has a name, a number and a place.

### Logo, with variations

![Variations and sizes](revised/logo-variations.svg)

| Use | File | Notes |
|---|---|---|
| Site header, documents | [`jung-ai-lockup-horizontal.svg`](revised/logos/jung-ai-lockup-horizontal.svg) | Mark plus wordmark |
| Square spaces, avatars | [`jung-ai-lockup-stacked.svg`](revised/logos/jung-ai-lockup-stacked.svg) | Mark over wordmark |
| Icon | [`jung-ai-icon.svg`](revised/logos/jung-ai-icon.svg) | Down to 32 px. At 24 px and under, the small-size drawing (ten smaller squares, no outlines) |
| One color | [`jung-ai-icon-one-color.svg`](revised/logos/jung-ai-icon-one-color.svg) | 1st and 2nd are told apart by shape, not color |
| On dark | [`jung-ai-icon-reversed.svg`](revised/logos/jung-ai-icon-reversed.svg) | White, with a clay inset. Never blood red on obsidian: 1.50 : 1 |

Rules: never recolor or move the two marked cells; clear space of one cell on every side; the
wordmark is live text in Oswald SemiBold and must be converted to outlines before real use. A small
grid with **one** cell filled in gray or black is a position key for an archetype card (see the
home page). It is not the logo.

**What the mark claims, and what is not known.** Sage is the solid cell and Caregiver the inset.
That is the blend Assignment 7 intends. It has **not been measured**. When Jung AI's own home-page
copy is run through Jung AI, the cells must match the result, or the copy or the mark is wrong.
And when the motivation groups are assigned, the order changes once and the two cells move with it.

### Palette

![Palette](revised/palette.svg)

| Name | Hex | Role | Why |
|---|---|---|---|
| Obsidian | `#1B1B1B` | Text, the mark, dark panels | The parent site's own near-black |
| White | `#FFFFFF` | Page ground | The parent's ground. It also leaves the off-white page that the class and Markup AI share |
| Blood Red | `#7A0000` | 1st archetype; the one primary button | The parent's red. 11.49 : 1 on White |
| Warm Clay | `#A89068` | 2nd archetype, as a fill only | The parent's clay. It replaces Ink Blue, and is lighter than the red, so the two differ in gray |
| Walnut | `#5C4520` | 2nd archetype, as text | New. Clay darkened until it passes AA (9.02 : 1) |
| Dim Gray | `#4A4D4F` | Captions, secondary text | The parent's |
| Mist | `#797C7F` | Fill for the other ten; shapes only | The parent's. 4.20 : 1 on White: a shape, never text |
| Clay Wash | `#F3EDE2` | Cards and panels | New. Clay lightened |

All text pairs pass AA. The lowest text pair is Warm Clay on Obsidian, **5.62 : 1**. The lowest
shape pair is Warm Clay on White, 3.06 : 1, which passes the 3 : 1 rule narrowly; the 2nd archetype
therefore always carries a dashed cap and the written "2ND" as well. Full table:
[`revised/contrast-report.md`](revised/contrast-report.md). Keyboard order, focus states and
screen-reader labels are **not checked**; they need a built page.

### Type system

![Type system](revised/type-system.svg)

| Job | Face | License | Rule |
|---|---|---|---|
| Labels | [Oswald](https://fonts.google.com/specimen/Oswald) 600, capitals, tracked | SIL Open Font License | Result labels, archetype names, the wordmark. Never a full sentence |
| Headlines | Oswald 500, sentence case | | 56 / 1.1 on desktop, 36 on phones |
| Body and interface | [Inter](https://fonts.google.com/specimen/Inter) 400 and 700 | SIL Open Font License | 16 / 1.6. Kept on purpose: see below |
| Data | [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono) 400 and 700 | SIL Open Font License | Scores, tags, two-letter codes, captions under charts |

Spacing, the 8 px unit, 44 px touch targets and the page grid stay as in Assignment 8. Corners go
from 4 px to 0.

**Where it plays safe, as a decision.** Inter stays for running text. The audit says Inter is
common, and dropping it was the easy answer. It stays because the project page lives on a site set
entirely in Inter, and because body text in a monospace face was tried on the direction sheet and
was tiring to read.

### Imagery direction

No photograph or generated image is included; choosing and licensing images is a person's job.

- **Photographs: grids found in the world.** A type case, a ledger page, a card-catalog drawer, a
  contact sheet, a seed tray, a wall of post boxes. Shot straight on, in flat light, cropped four
  by three. One cell in each picture is different from the rest.
- **Diagrams, not scenes.** Built from the same cells, in Obsidian on White, with one red at most.
- **Still ruled out:** glowing gradients, robots and brains; portraits of real people labeled with
  an archetype; any likeness of Carl Jung.

### The result card

![Revised result card](revised/result-card.svg)

Two things are **not designed**: how to draw confidence (a 44-word reading should look less sure
than a 4,000-word one), and "intended against actual," which was two shapes on one wheel and has no
drawing yet in cells. The wheel can stay inside the product as a chart if the team wants it; the
revision only stops using it as the logo.

### One sentence

The mark, the result and the home page are the same twelve cells in the same order, so the logo is
a reading of Jung AI's own copy that anyone can check.

### How this Sage differs from the class's shared Sage

The brief describes the shared Sage: dark ink on an off-white page, one accent, the same serifs.
That Sage looks wise. This one shows its working: no serif, no paper tone, twelve numbers on every
result, and a logo that is a small table. Whether that reads as calm or as stern is open, and is
the first thing to ask real readers.

---

## Component 5: Friction log (10 points)

The log is [`friction-log.md`](friction-log.md), copied below as written.

The brief asks for five things. Where each one is in the log:

| The brief asks for | In the log |
|---|---|
| The AI's first answer | 22:43 |
| Dead ends | The first 22:46 to 22:50 row (star chart, formula, a reworked wheel), the font row, and 22:54 |
| Turning points | 22:45 (Markup AI's page) and the "Turning point" row (Nina's grid) |
| Where the time went | 22:55 |
| Feedback | 22:55. None. **NOT DONE: needs a person** |

**What this log is.** It covers **one working session** of this worked example, on
**30 November 2026**, written by the AI assistant doing the work, during the work. The clock times are the machine's (`date`, Eastern time). Entries were written in four
batches, at 22:46, 22:52, 22:55 and 22:57, each covering the steps just finished. Where a minute was
not read off the clock, the row says so. It is **not** the multi-day journey the brief asks for. That part, with time away from the
work and feedback from a classmate, TA or instructor, is **NOT DONE: needs a person.** No entry is
backdated and no date is invented.

| Time | What happened |
|---|---|
| Before 22:42 | **Reading and looking, before any drawing.** Read the ground rules, Assignments 7 to 10, the docs and the brief. Rendered nine existing SVGs to PNG with `qlmanage` and opened them. Two things only looking could show. (1) The wheel at 32 px on the concepts sheet is a spinner; at lockup size it is still a spinner with two odd strokes. (2) On this machine the "Source Serif 4" headings are not Source Serif 4. The font is not installed, so every PNG shows the fallback serif. The identity I am auditing has never been seen here in its real typeface. `qlmanage` also crops wide files to a square, so the LinkedIn header showed only its left third. Need another renderer. |
| 22:43 | **The AI's first answer (baseline).** Ran one headless call, `baseline/run.sh`, with a plain request for one new direction. Saved unedited in `baseline/ai-first-answer.txt`. It gave "The Analyst's Lens": a hairline circle with 12 ruled marks, teal `#3A6B7E` and antique gold on a cool off-white, Cormorant Garamond with DM Sans, duotone archive photos. What I did with it: kept it as the thing not to do. It is the same answer as Assignment 8 with the hue turned: a ring of twelve, off-white ground, a scholarly serif, one cool accent. It even removes the one thing the old mark claimed (the two long spokes). |
| 22:45 | **Looked at seven competitor home pages** in a browser (top of page, 800 px wide) and read the computed fonts and colors off each page. Surprise: Markup AI is off-white (`#F8F8F2`), a serif headline and a red button. That is the Assignment 8 scheme almost exactly, on a direct competitor. Jasper also sets its headline in a serif. I had assumed the "book serif on paper" look set Jung AI apart from AI tools. It does not. Also read the Humanitarians AI project page: its stylesheet names `--hai-obsidian #1B1B1B`, `--hai-blood-red #7A0000`, `--hai-warm-clay #A89068`, and sets everything in Inter. |
| 22:46 to 22:50, minute not read | **Dead ends, before drawing anything.** (a) A star chart: twelve fixed points read by place and label. Dropped at once: twelve plus stars is the zodiac, and the Assignment 8 anti-references rule out the personality-quiz look. (b) A chemistry formula for a blend, "Sa·Ca", with two-letter symbols. Dropped as a mark: the periodic-table tile is a worn idea, and a formula says "science brand." I kept one piece of it: the twelve two-letter codes (In, Ev, He, Re, Ex, Sa, Ma, Lo, Je, Ca, Cr, Ru) for small cells. (c) Keeping the wheel and only changing its strokes. Every version I could think of was a clock, a dial or a spinner. Assignment 8 had already hit the clock. |
| 22:46 to 22:50, minute not read | **Turning point.** Looking again at my render of Nina's home wireframe: her "Twelve archetypes" section is a grid, four across and three down, in the fixed order. The wireframes also name four motivation groups. Four columns, four groups. The twelve do not have to be a circle. A grid has fixed positions too, it cannot spin, and it is already on her page. What sparked it was not a taste of mine. It was a choice already visible in Nina's layout, next to the parent site's three named colors. |
| 22:46 to 22:50, minute not read | **Font trouble with the baseline.** My first type picks for the music direction were EB Garamond and DM Sans. The AI baseline had just proposed Cormorant Garamond and DM Sans. I was about to hand back its answer as my own. Changed that direction to Montserrat, with Garamond italic only for small labels, and noted the overlap that remains. Also limited every pairing to open-license faces that are installed on this machine, so the renders show the real faces this time. |
| 22:51 | **First build, first look.** 20 SVGs, all parse. Rendered with Inkscape, which keeps the full width. What was wrong: (1) the result cells were squat, about 50 px of well, so a score of 68 and a score of 42 looked alike; (2) on the result card the footnote printed on top of the evidence panel; (3) on the home page the last nav item ran under the button and the footer covered the bottom row of cards; (4) on the LinkedIn header the headline ran into the grid; (5) in the before-and-after, "Jung" and "AI" overlapped, because I had placed two text runs by guessing the width of a font that is not installed; (6) the mark at 16 and 24 px was gray mush: twelve outlined squares do not survive that size. |
| 22:52 | **Fixes.** Taller cells, set per drawing. Moved the footnote, lengthened the pages, tightened the nav, shrank the header headline. The wordmark is now one text run with a colored span, so no width is guessed. For the mark: a second, small-size drawing under 28 px with no outlines (ten small squares, the 1st a full cell, the 2nd three-quarters). I did not want two drawings of one mark. The outline version is the better logo and the worse favicon, and I could not make one drawing do both. Also corrected the competitor chart: I had starred whole rows as "judged by eye" when only some values were, and for Writer I had typed its text color as its ground. |
| 22:53 | **Second look.** The small mark was now too thin: ten specks. Made the ten squares larger. Looked at every sheet again. The cover-test note box overflowed its border; shortened the words. The type sheet cut off its last line; made it taller. |
| 22:54 | **Choosing.** Put the three sheets side by side. Proof marks is the most honest about what the product does and the least new: it is Assignment 8 with different underlines, and after seeing Markup AI's page I cannot recommend a red-marked serif page to a team that competes with a company of that name. The score is the most fun and the least true: Jung AI reads text. Twelve cells is the only one where the mark, the result and Nina's page are the same drawing. Chose it as the recommendation. |
| 22:55 | **The hardest decisions, and what is still unsettled.** (1) Inter. The audit says Inter is everywhere, so the easy move was to drop it. I kept it for running text because the parent site is set in it and because my first idea, body text in a monospace face, was tiring to read on my own sheet. That is a decision I can defend, and it is also the least "pushed" part of the revision. (2) Oswald for a Sage. The capitals are loud. I limited capitals to labels and set sentences in sentence case. Looking at the home page render, the headline is still heavier than the old serif. I could not settle by eye whether it reads as calm. That is a question for Nina and for a test with readers. (3) Two drawings of one mark. Still do not like it. (4) Blood red on a dark ground fails (1.50 : 1), so on dark the 1st cell turns white and the red disappears. I accepted that; the other choice was a second, lighter red, and one red is a rule worth keeping. (5) Warm clay passes as a shape on white by a hair (3.06 : 1). It is the parent's color, so I kept it and added the dashed cap and the written "2ND" so nothing depends on it. |
| 22:55 | **Where the time went.** By the clock this whole session is about a quarter of an hour, which is the plainest evidence that it is not the journey the brief means. In order of effort: reading and looking at the old work; the render-look-fix loop (three rounds); the competitor pages. The idea itself took the least time. Nothing here sat overnight. The brief's advice to gather, step away and come back was not followed, because an assistant in one session cannot do it. |
| 22:55 | **Feedback.** None from a person. No classmate, TA or instructor saw this. **NOT DONE: needs a person.** The first feedback this revision needs is Nina's and Nik Bear Brown's, starting with one question: does a grid of twelve squares read as Jung AI, or as a calendar? |
| 22:57 | **Writing it up.** Wrote the README. While writing the audit I had to change one claim. I had planned to say the new mark "passes" the ownable test. It does not, yet: it claims Sage first and Caregiver second, and that blend has never been measured on Jung AI's own copy. The old wheel made the same unmeasured claim. Wrote it as open. |

---

## Component 6: Rollout plan (5 points)

Nothing below has been applied outside this folder. No other folder was touched, and nothing was
published, deployed or posted.

### The three pieces the brief asks to see

**Home page, with the new identity applied.** Nina's sections and words, unchanged. The twelve
cards are the logo at page size, and each card carries a position key.

![Home page, revised](rollout/homepage-revised.svg)

**LinkedIn banner**, 1584 × 396. The lower-left corner is kept clear for the profile photo
([safe-area version](rollout/linkedin-header-1584x396-safe-area.svg); the 460 × 246 px area is the
Assignment 9 estimate).

![LinkedIn header, revised](rollout/linkedin-header-1584x396.svg)

**One social post**, 1200 × 1200, built on the real run.

![Social post, revised](rollout/social-post-1200x1200.svg)

### What must be decided first

| # | Decision | Who |
|---|---|---|
| 1 | Is Twelve cells the direction, or one of the others, or none? | Nina and Nik Bear Brown |
| 2 | Fill in the taste worksheet, and see whether the choice survives it | Nina and Nik Bear Brown |
| 3 | Does the grid read as Jung AI or as a calendar? Is the Oswald headline calm enough for a Sage? Show the icon and the home page to five people | A person |
| 4 | Run Jung AI's own home-page copy through Jung AI. Do Sage and Caregiver lead? | Whoever runs the workflow |
| 5 | Assign the archetypes to the four motivation groups. The order of the cells changes once | Nina |
| 6 | The name. Nothing is filed or printed until the attorney review | Nik Bear Brown |

### Where it gets applied, in order

| # | Where | What changes | Who |
|---|---|---|---|
| 1 | **Site draft**, [`../09-digital-presence/site/`](../09-digital-presence/site/) | The color variables in `style.css`; the font link (Oswald and JetBrains Mono in, Source Serif 4 out); the header and footer icon and the favicon (small-size drawing); the twelve `position-*.svg` dials become position keys; the three chart SVGs are redrawn in cells; `accessibility/contrast-results.md` is recomputed. The words and page structure do not change | Whoever maintains that folder, with Nina's review |
| 2 | **Project page**, [humanitarians.ai/jung-ai](https://www.humanitarians.ai/jung-ai) | Little. The page is already Inter, white and blood red. Add the mark and one result drawn in cells | Nik Bear Brown: the site and its deploy are his |
| 3 | **Repo README and charts**, [`../../README.md`](../../README.md), [`../../visualizations/`](../../visualizations/) | Add the lockup. The five charts still use a bright blue and an orange that Assignment 8 flagged; move them to this palette | A person or an assistant session, with approval |
| 4 | **LinkedIn header** | Export [`rollout/linkedin-header-1584x396.svg`](rollout/linkedin-header-1584x396.svg) to PNG with the text as outlines; check the live preview; upload. The 1512 × 256 company cover is not redrawn yet | A person with the account |
| 5 | **Substack** ("Who It Sounds Like", [Assignment 10](../10-brand-storytelling/README.md)) | Logo: the icon. Background `#FFFFFF`, accent `#7A0000`. The banner and the article visual are not redrawn yet. The publication does not exist yet | A person with the account |
| 6 | **Result screens** (Single, Mixed, the phone layout, and the undesigned Confused screen) | The result card above is a proposal for the Mixed screen. Single and Confused need drawing in cells; confidence and intended-against-actual need a design | Nina, in her Figma file |

### Still to update before December 19

- The Assignment 9 site files, the fact sheet and the company cover (not redrawn here).
- The Assignment 10 Substack banner, logo, brand-family sheet and article visual.
- The Assignment 8 style guide: logo rules, color application and chart rules, rewritten for cells.
- Single and Confused result cards; a phone-width result.
- A real mood board: the grid photographs, chosen and licensed by a person.
- "Jung AI" or "JungAI": the wordmark says the first and the buttons say the second.
- The Figma board and the PDF export.

---

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Distinctiveness audit (5) | Done | Four tests run by looking at renders and at seven live competitor pages (URLs and date given). Classmates' work was not seen. No test with people. |
| Personal taste inventory (10) | NOT DONE: needs a person | A person's taste cannot be supplied by an assistant. The worksheet, the five example slots and three questions are ready. Evidenced signals from the project's own material are listed separately and labeled. |
| Three new directions (10) | Partly | A saved AI baseline and three drawn directions, two borrowed from fields outside design, each with a mark, palette, type, a result built on real output, and computed contrast. They draw on evidenced signals, not on a filled-in taste inventory, and were made in one sitting by an AI. |
| Revised identity, with before-and-after page (10) | Partly | Logo with five variations, palette with hex and reasons, type system, imagery direction, before-and-after, one sentence, four of five elements changed. It is a recommendation; the team's decision is not made. No photographs chosen. |
| Friction log (10) | Partly | Real entries with machine clock times for one working session on 30 November 2026. **The multi-day journey and feedback from a person are NOT DONE: needs a person.** |
| Rollout plan (5) | Partly | Home page, LinkedIn banner and one social post drawn in the new identity; decisions, order, owners and a to-do list written. Nothing is applied, exported, uploaded or posted. |
| Pushing the envelope, relative to the class (50) | Not assessed | It is a ranking against classmates and cannot be self-scored. |
| Work done in Figma; one PDF with six labeled components | NOT DONE: needs a person | Markdown and SVG by project rule. Sections carry the brief's six labels and every SVG drops into Figma as editable shapes. Export needs a signed-in person. |
| Tests with real people (spinner, calendar, calm) | NOT DONE: needs a person | Named in the rollout decisions. No results are claimed. |
| Jung AI's own blend measured | NOT DONE: needs a person | The mark claims Sage first and Caregiver second. That has not been run. |
