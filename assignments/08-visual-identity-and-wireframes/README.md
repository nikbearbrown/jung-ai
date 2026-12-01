# Assignment 8: Visual Identity and Website Wireframes, worked for Jung AI

**Summary.** This is Path B: the Madison tool as a startup brand. The look follows the brief: a
Sage that shows its evidence, with a Caregiver's warmth. The chosen logo is a 12-spoke wheel whose
two long spokes are Jung AI's own blend. The palette keeps the wireframes' near-black, off-white and
deep red and adds one blue; every text pair was computed and passes WCAG AA. The five site pages
are Nina's design, redrawn here as low-fidelity SVG from the written description. Every SVG is
drawn by [`build.py`](build.py) and parses as XML. The Figma board, real mood-board images and
tests with people are not done and are marked.

```
python3 build.py     # redraws every SVG, rewrites the contrast report, checks each SVG parses
```

| Board section | Files |
|---|---|
| [Creative brief](#component-1-creative-brief-20-points) | this page |
| [Logo iterations](#logo-development) | [`logos/`](logos/) |
| [Mood board](#mood-board) | [`moodboard/`](moodboard/) |
| [Style guide](#brand-style-guide-start-in-figma) | [`style-guide/`](style-guide/) |
| [Wireframes](#component-3-website-wireframes-30-points) | [`wireframes/`](wireframes/) |
| [Interactive annotations](#interactive-element-planning) | this page |

Drag any SVG onto a Figma or FigJam canvas and it arrives as editable shapes and text.

---

## Component 1: Creative Brief (20 Points)

One page. Adapted from [docs/creative-brief.md](../../docs/creative-brief.md) and
[Assignment 7](../07-brand-strategy-and-naming/README.md). Nothing in it is new strategy.

### Brand Objective

Give brand teams and individuals a fast, objective way to see whether their copy, human or AI,
expresses the archetype they have chosen. Put more shortly: know who your brand sounds like.

### Target Audience

| | Who |
|---|---|
| **Primary** | Brand managers and agency creative teams who publish a lot of copy, much of it now written by AI |
| **Secondary** | Students, job seekers, freelancers and executives building a personal brand |
| **Third** | Students and teachers learning the archetypes from real examples |

### Key Message (Your UVP)

Copied word for word from Assignment 7:

> Jung AI helps brand teams, and people writing about themselves, see who their copy sounds like,
> by scoring it against all 12 archetypes and showing the top two, how sure it is, and whether the
> voice is single, mixed or confused.

### Tone and Style

**The Sage, with a Caregiver's manner.** Sounds clear, calm and exact; truthful and kind, with no
flattery. Looks restrained and text-first: evidence on the page, decoration off it.

### Visual Direction

A reference book that someone has written in: off-white paper, near-black type, thin rules, and
one deep red used the way an editor uses a pen, to mark the thing that matters. The course book
describes the Sage's look as restrained, high-contrast and low-saturation, where color organizes
information and does not decorate; that is the rule here. The Caregiver shows in the warmth of the
paper and the plain, human sentences, not in soft shapes.

### Success Metrics

No number is invented here. The product requirements set three measures and leave the targets
open, so the brand measures hang on those:

| Measure | Target | State |
|---|---|---|
| A first-time reader can explain a result without help | To be set | Not tested. Needs sessions with real people. |
| Jung AI's results agree with expert brand strategists | To be set (requirements) | Not measured. |
| The same copy gives the same result when run again | To be set (requirements) | Not measured. |
| People asked "what does this tool do?" after 10 seconds on the home page answer in the key thought's terms | To be set | Not tested. Needs a person to run it. |
| Every text and background pair on the site meets WCAG AA | All pairs | **Done for this palette.** [Report](style-guide/contrast-report.md). |

---

## Component 2: Visual Identity Development (30 Points)

### Logo Development

Five concepts, drawn as SVG by the script. Tools named in the brief (Figma, Adobe Express, Canva
AI) were not used; no account was opened. All five avoid any likeness of Carl Jung and any existing
company's imagery.

![Five logo concepts at 120, 64 and 32 px, and the chosen lockup](logos/concepts-sheet.svg)

| # | Concept | Type | The idea | What works | What does not |
|---|---|---|---|---|---|
| 1 | **Spoke wheel** [`concept-1.svg`](logos/concept-1.svg) | Icon | Twelve spokes in the product's fixed order, Innocent at 12 o'clock, going clockwise. Two are longer: the Sage spoke (deep red) and the Caregiver spoke (blue). The logo is Jung AI's own result. | It is the product's signature picture, the wheel. It holds at 32 px and still reads at 24 px. It teaches the rule that position, not color, says which archetype. | At a glance it can read as a "loading" spinner. See the rules below. |
| 2 | **Two of twelve** [`concept-2.svg`](logos/concept-2.svg) | Icon | Twelve dots in a ring, the top two larger and colored. | Says "top two of twelve" directly. Friendly. | At 32 px the ten small dots thin out to specks. It shows only the winners, and the product's point is the whole blend. |
| 3 | **Wordmark** [`concept-3.svg`](logos/concept-3.svg) | Wordmark | "Jung AI" in the heading serif, "AI" in deep red. | The most Sage of the five: a name set like a book title. Needs no explaining. | Not usable as a favicon. It rests entirely on a name that has not been cleared (Assignment 7). |
| 4 | **J dial** [`concept-4.svg`](logos/concept-4.svg) | Lettermark | A geometric J inside a dial of twelve ticks. | Compact. Reads as an instrument. | A clock, or a timer. And it ties the mark to the letter J: if the name changes, the logo goes with it. |
| 5 | **Blend shape** [`concept-5.svg`](logos/concept-5.svg) | Icon | The result shape itself inside a twelve-sided frame. | The most literal picture of what a result looks like. | An odd, sharp blob. At 32 px it is unreadable, and it looks different for every blend, so it cannot be one fixed mark. |

**How the thinking went.** The first idea was the result shape (5), because it is the most honest
picture of the product. Drawn small, it failed. The dial (4) fixed the size problem and lost the
meaning. The dots (2) kept the meaning and lost the blend. The spoke wheel (1) keeps both: twelve
fixed positions, and a shape that still says "a blend" when two spokes are longer. The wordmark (3)
was never competing with the icons; it sits beside the chosen one.

#### Final selection: concept 1, the spoke wheel, with the wordmark

![Jung AI lockup](logos/jung-ai-lockup-horizontal.svg)

**Why this one, not the others**

- **It is the brief made visible.** The Sage shows evidence; this mark is a small chart. The two
  long spokes are a real claim (primary Sage, secondary Caregiver) that anyone can check by pasting
  Jung AI's own copy into Jung AI.
- **It survives small sizes.** On the size sheet it is the clearest of the four icons at 32 px, and
  it still reads at 24 px.
- **It survives a name change.** Assignment 7 found the name carries legal risk. The wheel has
  nothing to do with the letters J-U-N-G. If the name becomes Twelvespoke, the mark is already
  right.
- **It works in one color.** The long spokes are longer, not only colored, so the meaning holds in
  black, in white, and for people who do not see red.

**Honest weakness.** Twelve even spokes are the shape of a loading spinner. Two rules follow: the
mark is never animated to rotate, and it is never used as a progress indicator (the Analyzing
screen uses a bar). Whether people still read "loading" is a question for a test with real people.
**Not tested.**

**Variations**

| Use | File | Notes |
|---|---|---|
| Site header, documents | [`jung-ai-lockup-horizontal.svg`](logos/jung-ai-lockup-horizontal.svg) | Icon plus wordmark |
| Square spaces, social avatar, large print | [`jung-ai-lockup-stacked.svg`](logos/jung-ai-lockup-stacked.svg) | Icon over wordmark |
| Mobile header, favicon, app tab | [`jung-ai-icon.svg`](logos/jung-ai-icon.svg) | Icon alone, down to 24 px |
| One-color print, stamps | [`jung-ai-icon-one-color.svg`](logos/jung-ai-icon-one-color.svg) | All Ink |
| Dark backgrounds | [`jung-ai-icon-reversed.svg`](logos/jung-ai-icon-reversed.svg) | All Paper. Never red or blue on Ink: the computed contrast is 1.87 and 1.97. |

At billboard scale the stacked lockup is the one to use: the spokes are simple strokes with round
ends and hold at any size. **The wordmark is live text.** It needs Source Serif 4 installed, or it
falls back to Georgia. Convert it to outlines in Figma before it is used anywhere real.

### Mood Board

A specification, not a collage. No third-party images are downloaded or embedded.

![Mood board](moodboard/moodboard.svg)

#### Color system

The wireframes use near-black, off-white and deep red. That is the starting point and it stays.
The exact hex values in Nina's Figma file were not read; the values below are proposed in the same
scheme. Coolors was not used; the values were chosen and checked by the script.

![Palette](moodboard/palette-swatches.svg)

| | Name | Hex | Role | Why |
|---|---|---|---|---|
| Primary | **Ink** | `#1C1C1C` | Text, headings, logo | A near-black, softer on off-white than pure black, and still 15.95 : 1. Already the ink in the project's chart script. |
| Primary | **Paper** | `#FAF7F2` | Page background | Warm off-white. The warmth is the Caregiver in the blend. |
| Primary | **Deep Red** | `#8C1D18` | The one accent: primary button, the top archetype | The red of an editor's pen. Dark enough to pass AA as text (8.53 : 1 on Paper), so it never has to be lightened to be read. |
| Secondary | **Ink Blue** | `#1F4E79` | Links, the second archetype | **The one addition.** See below. |
| Secondary | **Stone** | `#5F5A54` | Secondary text, captions | A warm gray that still passes AA as text (6.39 : 1). |
| Secondary | **Graphite** | `#8A877F` | Chart marks for the other ten archetypes | Shapes only. At 3.36 : 1 it passes for graphics and fails for text. |
| Neutral | **Rule** | `#D9D6CF` | Hairlines, chart grid, card borders | Decoration only (1.36 : 1). Nothing a reader needs may depend on it. |
| Neutral | **White** | `#FFFFFF` | Cards and form fields | Lifts a card off the Paper ground without a shadow. |

**The one change to the starting scheme, and why.** A result always has two things to point at:
the top archetype and the second. One accent cannot mark both. Links also need a color, and red
links beside a red button make two things shout. So one blue is added, as dark as the red.
Nothing else was added.

**One change to recommend outside this folder.** The five charts in
[`../../visualizations/`](../../visualizations/) use a brighter blue (`#2a78d6`) and an orange
(`#eb6834`). Computed against white they are 4.42 : 1 and 3.20 : 1: fine as shapes, both below AA
as text. They should move to Deep Red and Ink Blue so the product and its charts share one palette.
Those files were not touched.

#### Typography

| | Typeface | License | Use | Why |
|---|---|---|---|---|
| **Heading** | [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4) | SIL Open Font License | Headlines, archetype names, the wordmark | A book serif: reads as considered and written, which is how a Sage should look. The course book names it for Sage brands. |
| **Body and interface** | [Inter](https://fonts.google.com/specimen/Inter) | SIL Open Font License | Paragraphs, buttons, forms, chart labels, numbers | Clear at small sizes on screens. Already the face in the project's charts. Use its tabular figures so scores line up. |
| **Accent** | None | | | Two faces are enough. A third would be decoration. |

#### Visual style

- **Photography.** Used rarely. Real desks, paper, hands, daylight. Objects of reading and
  marking: a proof with pencil marks, a field guide, a card catalog. No stock "AI" imagery (glowing
  brains, robots, blue circuitry). No portraits of real people labeled with an archetype; the
  wireframes already rule that out. No picture of Carl Jung as a brand image.
- **Illustration.** Diagrams, not scenes: thin Ink lines on Paper, flat, no gradients, one accent
  at most. The "Jung and the collective unconscious" slot in the wireframe should be a diagram of
  the idea, not a likeness.
- **Iconography.** One line weight, round ends, drawn on the same twelve-position logic as the
  wheel where it applies. Icons never stand alone for meaning; each has a text label.
- **Texture and line.** Hairline grids like notebook paper; underlines and letter tags like margin
  notes; flat paper. No glow, no glass, no drop shadows.

#### Inspiration grid: ten images to find

**Not assembled.** The brief asks for 8 to 10 curated images. Choosing and licensing them is a
person's job, and no third-party image is embedded here. Each slot says what to find and why it
belongs.

| # | Find an image of | Why it belongs |
|---|---|---|
| 1 | A reference-book page with handwritten margin notes | Evidence beside the text is the whole product. |
| 2 | A printed star chart or compass rose | Fixed positions around a circle, read by place and label. |
| 3 | An editor's proof with pencil marks | Red used to mark, kindly and exactly. |
| 4 | A library card catalog drawer | Twelve fixed categories; calm order. |
| 5 | Hand-set metal type in a tray | Words as made things, each chosen. |
| 6 | A plain desk, one notebook, daylight | The Sage's room: nothing performing. |
| 7 | A field guide plate with labeled parts | Naming what you see from its features. |
| 8 | An instrument dial with twelve marks | A reading, with a scale you can check. |
| 9 | Two people reading one page together | The Caregiver: over the shoulder, not across the desk. |
| 10 | A chalkboard diagram, half erased | Thinking that can be revised when the evidence changes. |

**Anti-references** (the book's term: what to avoid, and why):

- Glowing purple and blue gradients, sparkle icons. That is the Magician's look, and its shadow is
  hiding how the thing works.
- Bright, twelve-color personality charts with cartoon characters. That is the personality-test
  look, and Jung AI is not a personality test.
- Diagonals, speed lines, saturated red. That is the Hero's look, and it reads as selling.

### Brand Style Guide (Start in Figma)

The Figma file is not started; that needs a signed-in person. This is the content for it.

#### Logo usage rules

![Clear space and smallest sizes](style-guide/logo-usage.svg)

| Rule | Value |
|---|---|
| Clear space | One spoke length on every side |
| Smallest icon | 24 px |
| Smallest lockup | 120 px wide; below that, the icon alone |
| Placement | Top left of a page or screen. Never centered over a photograph. |
| On dark | The one-color Paper version only |
| Never | Rotate or animate it; recolor single spokes; change which spokes are long; use it as a loading indicator; put it on Deep Red or Ink Blue; add a shadow or outline |

#### Color application guidelines

| Where | Color |
|---|---|
| Page | Paper |
| Cards, form fields | White, with a Rule border |
| Text | Ink. Secondary text in Stone. |
| The one primary button on a screen | Deep Red fill, White label |
| Other buttons | White fill, Ink border, Ink label |
| Links | Ink Blue, underlined |
| Footer or a dark panel | Ink fill, Paper text |

Roughly: Paper and White carry the page, Ink carries the words, and Deep Red appears once or twice
on a screen. If a screen has three red things, two of them are wrong.

#### Contrast: every recommended pair, computed

Computed by `build.py` with the WCAG relative-luminance formula. The full table and the formula
are in [style-guide/contrast-report.md](style-guide/contrast-report.md). AA needs 4.5 : 1 for
normal text and 3 : 1 for shapes that carry meaning.

| Foreground | Background | Ratio | AA |
|---|---|---|---|
| Ink | Paper | 15.95 : 1 | Pass |
| Ink | White | 17.04 : 1 | Pass |
| Stone | Paper | 6.39 : 1 | Pass |
| Stone | White | 6.82 : 1 | Pass |
| Deep Red | Paper | 8.53 : 1 | Pass |
| Deep Red | White | 9.11 : 1 | Pass |
| White | Deep Red (button label) | 9.11 : 1 | Pass |
| Paper | Deep Red | 8.53 : 1 | Pass |
| Ink Blue | Paper | 8.11 : 1 | Pass |
| Ink Blue | White | 8.66 : 1 | Pass |
| White | Ink Blue | 8.66 : 1 | Pass |
| Paper | Ink | 15.95 : 1 | Pass |
| White | Ink | 17.04 : 1 | Pass |
| Graphite (shapes) | Paper | 3.36 : 1 | Pass for shapes (3 : 1) |
| Graphite (shapes) | White | 3.59 : 1 | Pass for shapes (3 : 1) |

Pairs **not** to use, with the reason computed:

| Pair | Ratio | Rule |
|---|---|---|
| Graphite as text on Paper | 3.36 : 1 | Graphite is for shapes. Use Stone for text. |
| Deep Red on Ink | 1.87 : 1 | Use the one-color Paper logo on dark. |
| Ink Blue on Ink | 1.97 : 1 | Same. |
| Rule on Paper | 1.36 : 1 | Decoration only. |
| Deep Red next to Ink Blue | 1.05 : 1 | They are the same lightness and differ only in hue. See the chart rules. |

That last row is the most useful thing the computation found. In grayscale, and for some
color-blind readers, the top and second archetype colors are the same. So color can never be the
only thing telling them apart.

The check covers color pairs. Keyboard order, focus states and screen-reader labels are also in
the requirements and are **not checked here**; they can only be checked on a built page.

#### Type scale and spacing

Sizes follow the Sage scale in the course book (chapter 9).

| Style | Face and weight | Size / line height |
|---|---|---|
| Display, H1 | Source Serif 4, 600 | 56 / 1.1 (36 on phones) |
| H2 | Source Serif 4, 600 | 36 / 1.2 |
| H3 | Source Serif 4, 600 | 24 / 1.3 |
| Body | Inter, 400 | 16 / 1.6 |
| Interface, buttons | Inter, 700 | 14 |
| Caption | Inter, 400 | 13 / 1.4 |

| Spacing | Value |
|---|---|
| Base unit | 8 px. Every gap is a multiple: 8, 16, 24, 32, 48, 64, 96. |
| Page | 12 columns, 1100 px wide at most, 24 px gutters |
| Reading width | About 60 to 70 characters a line |
| Between sections | 96 px on desktop, 64 px on phones |
| Inside a card | 24 px |
| Corners | 4 px. Nothing pill-shaped except filter chips. |
| Touch targets | At least 44 px tall |

#### Tone examples

Written for this guide as illustrations. They are not copy from the product.

| Situation | Sounds like Jung AI | Does not |
|---|---|---|
| A Single result | "Your copy reads as Explorer. One archetype clearly leads. Here are the phrases behind it." | "Congratulations, you're an Explorer!" |
| A Mixed result | "Your copy is pulling in two directions: Magician and Jester. Readers may get two impressions." | "Uh-oh, your brand has an identity crisis." |
| A Confused result | "No archetype leads in this copy. That can happen with short text. Here is what we found." | "Your brand voice is a mess." |
| Not enough text | "This is too short to read with confidence. Paste a longer piece and try again." | "Error: insufficient input." |
| Personal copy | "This describes how the writing presents you. It is not a description of you." | "Your personality type is Sage." |
| When unsure | "Two readings are close. Treat this as evidence, not a verdict." | "97% accurate AI analysis." |

#### Data visualization rules

From [docs/visualizations.md](../../docs/visualizations.md), restated as rules, with the palette
applied.

![A result drawn in the brand palette](style-guide/data-viz-sample.svg)

1. **Position and a text label say which archetype. Color never does.** Never twelve colors.
2. **Color is only for emphasis.** Deep Red for the top archetype, Ink Blue for the second,
   Graphite for the other ten. Three at most.
3. **Because the red and the blue are the same lightness (1.05 : 1), each also carries a second
   signal:** a written "1st" or "2nd," and a solid line against a dashed one. The wireframes already
   do this for phrase tags (a letter tag and an underline style, WCAG 1.4.1).
4. **The order around the wheel is fixed** and is never re-sorted by score, so the same shape
   always means the same thing. Until the motivation groups are assigned, the order is the one in
   the fixed decisions: Innocent, Everyman, Hero, Rebel, Explorer, Sage, Magician, Lover, Jester,
   Caregiver, Creator, Ruler.
5. **Neighbors should be relatives.** When the four motivation groups get their archetypes, put
   group members next to each other. That will change the order once, and the logo's two long
   spokes must move with it.
6. **Show confidence as well as score.** A shape drawn from 40 words should look less sure than one
   drawn from 4,000. How to draw that is not designed yet.
7. **Every chart says what its numbers are.** A sample is labeled "Illustrative scores."

---

## Component 3: Website Wireframes (30 Points)

**Credit.** The five site pages are **Nina's design**, in her
[Figma file](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design). The
drawings below are low-fidelity SVGs **redrawn from the written description** in
[docs/wireframes.md](../../docs/wireframes.md). The sections, their order and the words come from
that description. Exact sizes and positions are this redraw's reading, not a trace of her frames.
Square brackets mark placeholders that are still placeholders in her design. The phone home page is
the one drawing here that is not hers.

Wireframes are in gray on purpose: structure first, color later.

### How the brief's five pages map to Nina's five

| The brief asks for | Jung AI has | Gap |
|---|---|---|
| Homepage | **Home** | None. UVP in the hero, navigation, three calls to action. |
| About | **What's an Archetype?** and **Maya's Story** | The idea and an illustrative story are covered. Mission, vision, values and the true origin story (Assignment 7) are on no page yet. |
| Products / Services | **The 12 Archetypes** | Covered: 12 cards, a group filter, the three labels. |
| Team / Expertise | **How It Works** (its "Who made JungAI?" question) | Only one FAQ line. No team, timeline or credentials page. |
| Contact | Footer "About" column | No contact page or form is designed. |

### Home

![Home wireframe](wireframes/home.svg)

### What's an Archetype?

![What's an Archetype? wireframe](wireframes/whats-an-archetype.svg)

### The 12 Archetypes

![The 12 Archetypes wireframe](wireframes/the-12-archetypes.svg)

### Maya's Story

![Maya's Story wireframe](wireframes/mayas-story.svg)

The description says only that this is a long-form page of the customer journey. The six-row
layout, the two image slots and the closing band are this redraw's assumption and are labeled so in
the drawing. One suggestion for the real page: say near the top that Maya is an illustrative story,
as [docs/customer-story.md](../../docs/customer-story.md) does, so no reader takes its numbers as
results.

### How It Works

![How It Works wireframe](wireframes/how-it-works.svg)

### Mobile: Home at phone width (a proposal)

Nina's file has one phone layout, for the Single result. It has no phone home page, and the brief
asks for one. This one was drawn for this assignment at 375 px wide. **It is not Nina's.**

![Home at phone width](wireframes/home-mobile.svg)

What changes at phone width: the navigation folds into a menu button; the three hero buttons stack
with the primary one first; the video comes after the buttons, so the action is reachable without
scrolling past a video; the twelve cards go two across.

### User flow

Taken from the flow in [docs/wireframes.md](../../docs/wireframes.md), with the two missing
screens added as dashed boxes.

```mermaid
flowchart TD
  HOME[Site: Home] --> WHAT[Site: What's an Archetype?]
  HOME --> TWELVE[Site: The 12 Archetypes]
  HOME --> MAYA[Site: Maya's Story]
  HOME --> HOW[Site: How It Works]
  HOME -- Find your archetype --> Q1
  HOME -- Try JungAI --> T1
  HOME -. Sample result .-> SAMPLE[Sample result page: not designed]

  subgraph Quiz
    Q1[1 Start: whose brand?] --> Q2[2 Question, x5] --> Q3[3 Result: top two]
  end
  subgraph Tool
    T1[1 Paste copy] --> T2[2 Analyzing]
    T2 --> T3A[3a Single result]
    T2 --> T3B[3b Mixed result]
    T2 -.-> T3C[3c Confused result: not designed]
    T3A --> REF[Archetype reference]
    T3B --> REF
  end
  Q3 -- Test your copy against it --> T1
  TWELVE --> REF
  WHAT -- Try JungAI --> T1
  TWELVE -- Find yours --> Q1

  style SAMPLE stroke-dasharray: 5 5
  style T3C stroke-dasharray: 5 5
```

**The two main paths**

1. **"I have copy."** Home → Try JungAI → Paste → Analyzing → Result → Archetype reference.
2. **"I don't know my archetype."** Home → Find your archetype → five questions → Result → Test
   your copy against it → Paste.

A reader who is new to the idea goes Home → What's an Archetype? → Try JungAI.

### Interactive element planning

The numbers match the black circles in the drawings.

| # | Element | Where | What it does | Notes |
|---|---|---|---|---|
| 1 | **Try JungAI** button | Navigation, Home hero, What's an Archetype? | Opens the tool's Paste screen | The only solid button on a screen. Visible focus ring. |
| 2 | **Find your archetype** / **Find yours** | Home hero, The 12 Archetypes | Opens the quiz Start screen | |
| 3 | **Video** | Home hero | Plays on click only | Captions on, no autoplay, transcript link beside it (all in Nina's design). |
| 4 | **Archetype card** | Home grid, The 12 Archetypes | Opens that archetype in the Archetype reference | The whole card is one link. Hover and focus look the same. |
| 5 | **Group by motivation** filter | The 12 Archetypes | Shows the cards in the chosen group | The groups have no archetypes assigned yet, so the filter cannot be built. Chips are buttons that say which is pressed. |
| 6 | **Question rows** | How It Works | Open and close an answer | A button with an expanded or collapsed state. Answers are in the page, not loaded later. |
| 7 | **Current page** in navigation | Every page | Shows where you are | Underline and bold, not color alone. |
| 8 | **Menu button** | Phone | Opens the navigation | Proposal. Labeled "Menu" for screen readers. |

### Not designed yet

| Missing | Why it matters |
|---|---|
| **Confused result screen** | Confused is one of the three labels and appears in every legend, but only Single and Mixed have screens. It is the hardest result to word kindly. |
| **Sample result page** | The navigation links to it. Assignment 7's review of other product sites found that showing a real result early is the common pattern. |
| **Phone home page** | Proposed above. Needs Nina's review. |
| **About, team and contact** | Asked for by this brief. One page could carry mission, values, who made it and how to reach the project. Not drawn here. |
| **Motivation groups** | The filter exists; the assignments of archetypes to groups do not. |
| **Privacy answer** | "What happens to your copy" is still a placeholder in the design. |
| Screens for images, visual identity, video and sound | Phases 2 to 4. |

### Platform comparison

**From general knowledge of these products, not checked on 30 November 2026.** Features and prices
change; confirm on each site before choosing.

| Platform | What it is | Fit for Jung AI |
|---|---|---|
| [Vercel v0](https://v0.app/) | Writes React and Next.js code from a prompt; deploys on Vercel | Best fit. The site is not only pages: the Paste screen has to call the scoring workflow and draw a result. That needs real code, and the output is code the project keeps in its own repo. |
| [Framer](https://www.framer.com/) | A visual site builder with AI layout help | Good for the five content pages and the type. The quiz and the tool would have to be built elsewhere and embedded. |
| [Wix](https://www.wix.com/) | A general site builder with an AI site generator | Fast for a brochure site. Least control over markup, which matters for the accessibility requirements. |
| [Squarespace](https://www.squarespace.com/) | A template-based site builder | Handsome templates. The same limit as Wix for the tool screens. |

**Recommended for Assignment 9: v0 on Vercel**, because the tool screens need code and because the
palette and type above are simple enough to carry into code as a handful of variables. This is a
recommendation. The hosting account and the domain belong to Nik Bear Brown, and deploying is his
step.

---

## Madison Plus One Touchpoint

**The brief's question:** after generating the logo concepts and the mood board, does this look
like the brand described in the brief? The pipeline generates options; a person decides which one
is true.

**Answered for Jung AI, honestly.** The five concepts were generated by a script, and the choice
among them was made inside this worked example. So what follows is the reasoning a person should
check, not the +1 itself.

| Test from the brief | Does the chosen identity pass? |
|---|---|
| Sage: evidence over decoration | Yes. The logo is a small chart with a checkable claim. One accent, used to mark. |
| Calm | Mostly. A ring of spokes has some energy, and it can read as "loading." The colors and type are calm. |
| Kind, no flattery | Carried by the paper warmth and the wording of results more than by the mark. |
| Could it belong to any brand? | The palette and type alone could belong to any careful publisher. The wheel in a fixed order of twelve is what makes it Jung AI's. |
| Where the generated options were wrong | Concept 5 (the blend shape) was the most literal and the least usable. Concept 2 (the dots) looked friendliest and quietly dropped the idea that the whole blend matters. A generator would not have known that. |

**NOT DONE: needs a person.** Nina or Nik Bear Brown should look at the five concepts and the
board and say which is true to the brand. Two quick tests would help: show the icon alone to five
people and ask what it is; and paste Jung AI's own home-page copy into Jung AI, when it runs, to see
whether it scores Sage first and Caregiver second. If it does not, either the copy or the logo is
wrong.

---

## Latest project evidence (December 2026)

**Existing design sources:** [Nina’s strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System) · [Nina’s wireframes (Figma)](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design). Nina’s files are the design references; the SVG redraws and [new architecture diagrams](../../docs/architecture/) are separate repo artifacts, not new frames in those files.

Use the [multimodal diagram](../../docs/architecture/03-multimodal-analysis.svg) to sketch caption-only, image-only and paired evidence states. A missing image is unassessed. Use the [two-axis diagram](../../docs/architecture/04-brand-consistency.svg) to sketch separate panels for archetype interpretation and measured brand fit. Show the comparison period, channel and reference coverage alongside any result; make insufficient evidence a visible state. Those screens and user testing are still proposed. The original palette, logo and SVG wireframes below are unchanged.

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Creative Brief (20) | Done | Six fields, one page, UVP word for word from Assignment 7, tone and visual direction tied to the Sage and Caregiver blend. Success measures carry no invented targets; they are "to be set." |
| Visual Identity: logo concepts with rationale | Done | Five concepts drawn as SVG, each with what works and what does not; one chosen with reasons; five variations. Made by script, not in Figma, Adobe Express or Canva. |
| Visual Identity: mood board | Partly | Palette with hex and reasons, two open-license typefaces, photo, illustration and icon direction, and a board SVG. **The 8 to 10 real images are NOT DONE: needs a person** to choose and license them. Coolors was not used. |
| Visual Identity: style guide foundation | Done | Logo rules, color application, a computed contrast table (all recommended text pairs pass AA), type scale, spacing, tone examples, chart rules. Keyboard and screen-reader checks need a built page. |
| Website Wireframes: five pages | Done | Nina's five pages redrawn as SVG from the written description and credited to her. Not traced from Figma; positions are a reading. |
| Website Wireframes: mobile homepage | Partly | Drawn here as a proposal. It is not in Nina's file and needs her review. |
| Website Wireframes: the brief's About, Team and Contact pages | Partly | Mapped to the existing pages; the gaps are listed. No About, team or contact page is designed. |
| User flow, interactive elements, platform comparison | Done | Flow as a mermaid diagram, eight annotated elements, four platforms compared. The platform notes are from general knowledge and were not rechecked. |
| Madison Plus One | Partly | The judgment is written out. **A person's own decision on the logo and board is NOT DONE: needs a person.** |
| Tests with real people (spinner reading, 10-second test) | NOT DONE: needs a person | Described; not run. No results are claimed. |
| PDF document | NOT DONE: needs a person | Markdown and SVG by project rule. Someone exports it for Canvas if a PDF is required. |
| Figma board with labeled sections | NOT DONE: needs a person | Every section here is laid out to be placed on the board, and each SVG drops in as editable shapes. It needs a signed-in Figma account. |
| Quality / portfolio score (20) | Not assessed | It is a ranking against classmates and cannot be self-scored. |
