# Assignment 10: Brand Storytelling on Your Own Platform, worked for Jung AI

**Summary.** This is Path B: the Madison tool as a startup brand. Two 100-word stories are written,
one true (The Quest, the project's real origin and state) and one clearly labeled as illustration
(The Hero's Journey, using Maya from Nina's customer journey). The Quest is expanded into the
Substack About page and is the backbone of a 760-word article, "Nobody's brand is one archetype,"
which quotes real counts from the Assignment 4 batch run. Everything is a draft in this folder.
Creating the Substack, publishing, posting on LinkedIn and the screenshots are **NOT DONE: needs a
person.**

```
python3 measured_results.py > measured-results.txt   # the counts the article quotes, from the Assignment 4 run
python3 build.py     # draws the SVGs, counts words, writes paste-ready drafts, checks each SVG parses
```

| Board section | Files |
|---|---|
| [Two story arcs](#two-brand-story-arcs-25-points) | [drafts/story-1-the-quest.md](drafts/story-1-the-quest.md), [drafts/story-2-the-heros-journey.md](drafts/story-2-the-heros-journey.md) |
| [About page](#expanded-brand-story-your-substack-about-page-20-points) | [drafts/about-page.md](drafts/about-page.md) |
| [Publication setup](#publication-setup-and-brand-consistency-10-points) | [visuals/substack-logo.svg](visuals/substack-logo.svg), [visuals/substack-banner.svg](visuals/substack-banner.svg), [visuals/brand-family.svg](visuals/brand-family.svg), [drafts/welcome-email.md](drafts/welcome-email.md) |
| [The article](#the-article-25-points) | [drafts/article.md](drafts/article.md), [measured-results.txt](measured-results.txt) |
| [Custom visual](#custom-visual-10-points) | [visuals/article-visual-one-label-or-the-blend.svg](visuals/article-visual-one-label-or-the-blend.svg) |
| [LinkedIn promotion](#linkedin-promotion-5-points) | [drafts/linkedin-post-a.md](drafts/linkedin-post-a.md), [-b](drafts/linkedin-post-b.md), [-c](drafts/linkedin-post-c.md) |
| [Reflection](#reflection-5-points) | [drafts/reflection.md](drafts/reflection.md) |
| Word counts | [word-counts.md](word-counts.md) |

The words between the hidden `count` marks in this file are the single source. `build.py` counts
them and copies each one to `drafts/` for pasting. Voice throughout: the Sage, with a Caregiver's
manner ([Assignment 7](../07-brand-strategy-and-naming/README.md)). The strategy and the wireframes
are Nina's. Drag any SVG onto a Figma or FigJam canvas and it arrives as editable shapes and text.

---

## Part 1: Develop Your Brand Stories (45 Points)

### Two Brand Story Arcs (25 Points)

Two different frameworks, two different jobs. The first is the true account and can be used
anywhere. The second is an illustration and must always travel with its label.

#### Story 1. Framework: The Quest

Mission identified → obstacles faced → goal achieved. Path B angle: the origin story, why the tool
was built and what need it answered. Every fact is from the
[product requirements](../../docs/product-requirements.md) and the
[creative brief](../../docs/creative-brief.md). **Word count: 100.**

<!-- count:story-1-the-quest target=100 -->
Jung AI began with a question no dashboard answered: who does this copy sound like? Teams define a brand's personality with care, then lose it one post at a time. Their tools measure sentiment or check style rules. Our mission was a reading of personality, with the evidence shown. Three obstacles stood in the way. Experts disagree about archetypes. A language model can answer differently twice. Short copy says little. We built the first version anyway. Copy goes in, twelve scores come back, labeled Single, Mixed or Confused. The web version is drawn, not built. The question is now measurable.
<!-- /count -->

Where the goal stands, plainly: the first version runs; the web version does not exist; accuracy
has not been measured. The story says so and stops there.

#### Story 2. Framework: The Hero's Journey

Challenge encountered → transformation → return with solution. Path B angle: the problem the tool
solves, told through one user's pain. **Word count: 100** (the label line is not counted and is
not optional).

> **Illustrative.** Maya is a character from the customer journey Nina wrote for Jung AI. She is
> not a real customer, and nothing below is a result.

<!-- count:story-2-the-heros-journey target=100 -->
Maya has read brand copy for years, and lately it worries her. At a review, the dashboard glows green: every post positive, every post on message. Read aloud, the posts sound like several different companies. Sentiment says how copy feels. Nothing on the screen says who it sounds like. That night she writes the twelve archetypes on a napkin and starts marking lines by hand. A client who means to be a Magician turns out to swing between Innocent and Jester. They return to their prompts with that reading. Maya returns with a new first question: who is speaking here?
<!-- /count -->

Source: [docs/customer-story.md](../../docs/customer-story.md). The fee, the percentages and the
brand count in Nina's version are narrative devices and are left out here on purpose.

| | Story 1 | Story 2 |
|---|---|---|
| Framework | The Quest | The Hero's Journey |
| Whose story | The project's, in "we" | An illustrative user's |
| True or illustrative | True | Illustrative, labeled |
| Beginning, middle, end | The question; three obstacles; a working first version | The green dashboard; the napkin and the hand count; a new first question |
| Where it can be used | About page, LinkedIn About section, a talk bio | Only with its label: a talk, the site's Maya page |

---

### Expanded Brand Story: Your Substack About Page (20 Points)

The stronger arc is **Story 1, The Quest**: it is true, so it can carry an About page. Expanded
with the brief's five-point structure. **Word count: 317** (the brief asks for about 300).

<!-- count:about-page target=about_300 -->
Brand teams spend months deciding who a brand is. A Sage. A Hero. A Rebel. Then the brand starts to publish, and the personality goes out one post at a time. More of those posts are now drafted by AI.

When we looked at what teams use to check their copy, we found two kinds of tool. One measures sentiment: positive, negative, neutral. The other checks style rules: terms, tone, grammar. Both are useful. Neither answers the first question a strategist asks, which is who this sounds like. A post can be positive, correct and on style, and still sound like somebody else. Nothing was measuring that loss.

The turn came when we stopped looking for a winner. Archetypes are usually handed out one at a time: you are a Hero. But nobody's copy is all one archetype. Real writing is a blend, and the interesting cases are the ones where two archetypes share the lead, or none does. So Jung AI scores all twelve, every time, and says which of three things it sees: Single, Mixed or Confused.

Today a first version runs as an automation. Copy goes in, a language model scores it against the twelve, and the top two come back with a confidence level and a label. There is no screen yet. The web version is designed, by Nina, and not built. The readings have not been checked against expert strategists, so we claim no accuracy. Jung AI is a Humanitarians AI project led by Nik Bear Brown.

This publication is where we think out loud while we build. You will get short pieces on reading a brand's voice: what the twelve archetypes are, how a blend behaves, where a reading goes wrong. We show the evidence, and we say what we don't know. If you write for a brand, or about yourself, the question is yours too. Who does this sound like?
<!-- /count -->

| Point in the brief | Paragraph |
|---|---|
| Setup | 1. Teams define a personality, then publish it away one post at a time. |
| Rising action | 2. Two kinds of tool, and the question neither answers. |
| Turning point | 3. Stop looking for a winner. Score the blend. |
| Resolution | 4. What exists today, and what does not. |
| Takeaway | 5. What the reader gets, and the question handed to them. |

"Write it in your own voice" is the part a draft cannot do. See
[On Using AI](#on-using-ai-to-develop-your-stories).

---

## Part 2: Launch Your Substack and Publish (45 Points)

### Publication Setup and Brand Consistency (10 Points)

**Creating the publication is NOT DONE: needs a person.** It needs an account, an email address
and a decision about who signs the posts. Everything to paste in is below.

| Setting | Value | Why |
|---|---|---|
| **Publication name** | **Who It Sounds Like** | It is the key thought ("Know who your brand sounds like") as a title. It also survives a name change: Assignment 7 found that "Jung AI" needs a trademark attorney's review, and this title does not use it. |
| **Byline / "by" line** | A Jung AI publication | A person must decide whose name signs each post. No author is invented here. |
| **Tagline** | Evidence-first notes on brand voice and the twelve archetypes, from the Jung AI project. | One sentence that says what arrives in the inbox. |
| **Short description** | Short pieces on reading a brand's voice: the twelve archetypes, how a blend behaves, and where a reading goes wrong. Written while we build Jung AI. We show the evidence and say what we don't know. | For the publication's description field and search results. |
| **About page** | The 317 words above: [drafts/about-page.md](drafts/about-page.md) | |
| **Subdomain** | First choice `whoitsoundslike.substack.com`, second `jungai.substack.com` | **Availability not checked.** Substack shows it only during signup. |
| **Logo** | [visuals/substack-logo.svg](visuals/substack-logo.svg) | The wheel mark alone on Paper, square. Export to PNG at the size Substack asks for. |
| **Header / wordmark** | [visuals/substack-banner.svg](visuals/substack-banner.svg) | Mark, publication name in the heading serif, one Deep Red rule. Substack's exact banner sizes were not checked; resize on upload. |
| **Colors** | Background `#FAF7F2` (Paper), accent `#8C1D18` (Deep Red) | Substack lets a publication set a background and one accent. Both are from the Assignment 8 palette. |
| **Typeface** | A serif for headings and a sans for body, the nearest to Source Serif 4 and Inter that Substack offers | Its font list was not checked. |

![Publication logo](visuals/substack-logo.svg)

![Publication banner](visuals/substack-banner.svg)

#### Sections

| Section | What goes in it |
|---|---|
| **Readings** | One brand, one piece of public copy, all twelve scores and the phrases behind them. Always labeled as evidence about the writing, never a verdict on the brand. |
| **The Twelve** | One archetype at a time: its motivation, its shadow, what it sounds like. |
| **Build Notes** | What changed in Jung AI, what was measured, what is still unknown. |

#### Welcome email (draft)

<!-- count:welcome-email -->
**Subject:** Welcome. Here is what you signed up for.

Thank you for subscribing to Who It Sounds Like.

This is the notebook of the Jung AI project. We are building a tool that reads a piece of brand copy and shows which of the twelve brand archetypes it sounds like, how sure the reading is, and whether the voice is single, mixed or confused.

What you will get: short pieces, when we have something worth your time. Some are readings of real public copy. Some explain one archetype. Some are plain notes on what we built and what we still don't know.

What you will not get: a verdict on your brand, or a claim we can't show the evidence for.

One thing to try today. Take your own About page and mark each sentence with the archetype it sounds like. Reply and tell us what you found. A person reads the replies.

The Jung AI project
<!-- /count -->

The last line promises that a person reads replies. Someone has to agree to do that before this is
sent.

#### Brand-consistency checklist

| Check | Rule (from [Assignment 8](../08-visual-identity-and-wireframes/README.md)) | Substack | LinkedIn header | Website |
|---|---|---|---|---|
| Wheel mark, twelve spokes, Sage and Caregiver long | Never rotated, recolored or animated | Logo and banner drawn with it | Drawn with it | Header and footer use it |
| Paper ground `#FAF7F2`, Ink text `#1C1C1C` | Paper carries the page, Ink the words | To set in the theme: **needs a person** | Yes | Yes |
| One Deep Red accent `#8C1D18` | Once or twice on a screen | One rule in the banner | One rule | One primary button per page |
| Ink Blue `#1F4E79` only for links and the second archetype | | In the article visual only | In the mark only | Links |
| Headings in Source Serif 4, body in Inter | Two faces, no third | Nearest available: **needs a person** | Yes (live text, convert to outlines) | Yes, with fallbacks |
| Key thought appears | "Know who your brand sounds like." | As the publication name, shortened | Yes | Home page headline |
| Voice | Sage, with a Caregiver's manner: clear, calm, no flattery, limits stated | About page, article, welcome email | Tagline only | All pages |
| Evidence shown | Every reading shows what is behind it | Article quotes counts and names their source | Not applicable | "Where things stand" notice |
| Illustrative material labeled | | Story 2 label; visual says its scores are real and uncalibrated | Not applicable | Maya's Story label; chart captions |
| Credit to Mark and Pearson | | In the article | Not applicable | Footer of every page |

#### Side-by-side

**The screenshot is NOT DONE: needs a person.** The Substack and the LinkedIn page do not exist and
the site is not deployed. This is a drawn preview of the three headers, made by `build.py` from the
same brand code.

![Substack header, LinkedIn header and website hero, drawn](visuals/brand-family.svg)

What makes them cohesive: all three open with the same twelve-spoke mark and the same serif on the
same off-white, so they read as pages of one book. Each uses Deep Red exactly once, for the one
thing that matters there: a rule under the name, or the button. The words differ by place, but each
says the same thing in the same calm voice: know who your brand sounds like.

---

### The Article (25 Points)

**Draft, not published. Publishing is NOT DONE: needs a person.** Backbone: Story 1, The Quest. The
framework is visible in the subheadings: the mission, three obstacles, the goal reached.
**Word count: 760** (the brief asks for 600 to 800), counting the title, the subheadings and the disclosure line.

What it stands on:

| Claim in the article | Source |
|---|---|
| The twelve archetypes; Mark and Pearson applied Jung's archetypes to brands | Margaret Mark and Carol S. Pearson, *The Hero and the Outlaw: Building Extraordinary Brands Through the Power of Archetypes* (McGraw-Hill, 2001). Catalog record checked 30 November 2026: [WorldCat](https://search.worldcat.org/title/46282855). |
| Nina's board lists Apple as Magician, Pixar as Magician, Oatly as Jester; the book reads Apple as Outlaw, then Magician, arguably Ruler now, Pixar as Creator, Oatly as Outlaw | [docs/existing-material.md](../../docs/existing-material.md), "Where the brand mappings disagree." It cites [chapter 5 of *Branding and AI*](https://github.com/nikbearbrown/branding-and-ai/blob/main/chapters/05-brand-archetypes-as-a-system.md) by Nik Bear Brown. That page returned an error when fetched on 30 November 2026, so the chapter itself was **not re-read here**; the project document says its chapter 5 entries were checked against the chapter text. |
| The five inputs for reading a brand; the Sage's and Caregiver's shadows; the tool does not detect shadow drift | Same document, same chapter. |
| 50 readings, 37 brands, 24 Single, 7 Mixed, 19 Confused; reference archetype top in 20, top two in 29; top archetype held in 9 of 12 repeated pieces | [measured-results.txt](measured-results.txt), produced by [measured_results.py](measured_results.py) from `../04-scale-and-intelligence/runs/s50.jsonl` (run finished 30 November 2026, 22:31). |
| Four Seasons: reference Ruler; 107 words of home-page copy; Caregiver 72, Ruler 60, Mixed | `../04-scale-and-intelligence/outputs/handoffs/s50-four-seasons.json`. The home page was fetched by the Assignment 3 pipeline on 30 November 2026. |
| State of Jung AI | [docs/product-requirements.md](../../docs/product-requirements.md). |

Two cautions for whoever publishes. First, the counts come from one run of an Assignment 4 folder
that was still being finished when this was written; run `measured_results.py` again and fix the
numbers if that run was redone. Second, the article names a real company and quotes nine words of
its home page; the author should be comfortable with that, or swap in another reading.

<!-- count:article target=600_to_800 -->
# Nobody's brand is one archetype

*We read copy from 37 well-known brands against all twelve archetypes. The archetype on our own reference sheet came out on top in 20 of 50 readings.*

Our reference sheet gives Four Seasons one word: Ruler. That is how brand archetypes are usually taught, one brand and one word. Then we scored 107 words from the hotel group's home page, and the top archetype was Caregiver.

## The mission: who does this sound like?

Jung AI is a project built around one question. Sentiment tools tell you how copy feels. Style checkers tell you whether it follows the rules. We wanted to know who a piece of copy sounds like, measured against the twelve brand archetypes that Margaret Mark and Carol Pearson set out in *The Hero and the Outlaw* (2001).

The first plan was simple. Give every reference brand its one archetype. Score its copy. Check that the two match.

Three things got in the way.

## Obstacle one: the reference sheets disagree

Nina, the project's strategist, lists Apple as a Magician. The course book the project draws on reads Apple as an Outlaw when it was young, a Magician once it matured, and arguably a Ruler now. The two sources also split on Pixar (Magician or Creator) and on Oatly (Jester or Outlaw).

Neither source is wrong. An archetype is an interpretation, and it moves with the era.

## Obstacle two: copy is one input of five

The same book reads a brand from five inputs: its tagline, its visual language, what it refuses to do, how it treats the customer, and what it does when things go wrong. Copy carries the first of these, plus tone. A home page cannot show you how a company behaves in a bad week.

## Obstacle three: the copy itself is a blend

On 30 November 2026 we ran a first batch: 50 readings of public home-page and app-store copy from 37 brands on the reference sheet, with the brand names masked.

- 24 readings came back Single, 7 Mixed and 19 Confused.
- The sheet's archetype was the top score in 20 of the 50 readings, and in the top two in 29.
- Twelve pieces of copy were read more than once. The top archetype held in 9 of the 12.

This is not an accuracy score. It is one run, with one language model, on one piece of copy per brand, using label rules that are still starting values. Nobody has compared these readings with expert strategists yet.

It was still enough to retire the plan. One piece of copy does not carry one archetype.

![Before: one word, Ruler. After: all twelve scored, Caregiver first and Ruler second.](visuals/article-visual-one-label-or-the-blend.svg)

Four Seasons shows why. The page promises "a more personal, intuitive level of service and care." That is Caregiver language. Its lines about sought-after destinations and luxury residences are Ruler language. Caregiver scored 72 and Ruler 60, so the reading was Mixed. For a luxury hotel, that blend may be exactly right. A single label would have hidden it.

## The goal we reached: a way to read the blend

The quest ended somewhere other than one true label per brand. It ended with four habits, and they work without any tool.

1. **Score all twelve.** Ask how strongly the copy sounds like each archetype. Leave "which one is it?" for later.
2. **Read the top two and the gap.** One clear leader is Single. Two close together is Mixed. No leader is Confused.
3. **Ask for the phrases.** A reading without the lines behind it is a verdict. With them, it is evidence you can check.
4. **Compare it with what you meant.** A blend you chose is a voice. A blend you did not choose is drift.

One caution. Every archetype has a shadow: the Sage turns dogmatic, the Caregiver turns martyr. A blend reading does not catch that, and neither does Jung AI yet.

## Try it on your own page

Take your About page and a pencil. Mark each sentence with the archetype it sounds like. Count the marks. If two archetypes share the lead, decide whether you meant both.

Jung AI is being built to do that count for you and show its work. The first version runs today without a screen. The web version is designed and not built.

Subscribe to follow the build. And reply to tell us what your own page turned out to be.

*Jung AI is a Humanitarians AI project. The strategy is Nina's. This piece was drafted with Claude, an AI model, from the project's documents and its measured run, and reviewed by [name of the person who publishes it].*
<!-- /count -->

How it meets the brief:

| The brief asks | In the draft |
|---|---|
| A credible voice | It reports its own run, gives the counts, and says what they do not show. |
| The tool comes in naturally | It appears as the thing that produced the readings, and again in the last section. The four habits work without it. |
| Something useful | The four habits, and the pencil test. |
| Path B: make the reader care; before and after | Before: one word per brand. After: the blend, shown on a real page. |
| Framework visible | Subheadings: the mission, obstacle one, two and three, the goal we reached. |
| Headline and opening | The first two sentences set up a rule; the third breaks it with a number. |
| Scannable | Six subheadings, one list of counts, one numbered list, short paragraphs. |
| Call to action | Subscribe, and reply with your own result. |

The closing italic line has a blank for a person's name. It must be filled, or the line removed, by
the person who actually reviews it.

---

### Custom Visual (10 Points)

![One label, or the blend](visuals/article-visual-one-label-or-the-blend.svg)

[visuals/article-visual-one-label-or-the-blend.svg](visuals/article-visual-one-label-or-the-blend.svg),
1200 × 675, drawn by `build.py`. It was not made in Canva, Figma or Adobe Express; no account was
opened.

- **It adds to the message.** The article's claim is that one label hides a blend. The left panel
  is the label; the right panel is the same brand's page with all twelve scored.
- **The scores are real.** They are read from the Assignment 4 output file at build time. The
  caption says they come from one uncalibrated run, and prints the two repeat readings of the same
  copy, including the one where the order flipped.
- **On brand.** Paper ground, Ink type, Deep Red for the top archetype (solid line, "1st"), Ink
  Blue for the second (dashed line, "2nd"), Graphite for the rest. Position and a text label say
  which archetype; color never does
  ([chart rules](../08-visual-identity-and-wireframes/README.md#data-visualization-rules)).
- **Alt text** is in the SVG's `<title>` and in the article's image line.

Substack takes PNG or JPG, not SVG. Exporting it is one step in Figma: **needs a person**.

---

## Part 3: Promote and Reflect (10 Points)

### LinkedIn Promotion (5 Points)

**Posting is NOT DONE: needs a person**, and so is the screenshot of the post. Three caption
drafts. Each needs the article link, which exists only after publishing, and the article visual as
its image.

**A. Leads with the number**

<!-- count:linkedin-post-a target=2_to_3_sentences -->
We scored public copy from 37 well-known brands against all twelve brand archetypes. The archetype on our own reference sheet came out on top in 20 of 50 readings, and in one case a brand filed under Ruler read as Caregiver first. Here is why that is not a failure, and four habits for reading the blend. [link]
<!-- /count -->

**B. Leads with the reader's own page**

<!-- count:linkedin-post-b target=2_to_3_sentences -->
Take your About page and a pencil, and mark each sentence with the archetype it sounds like. Most pages will not come out as one archetype, and ours did not either when we ran 50 readings to check. The piece explains how to read a blend, and when a blend is a voice and when it is drift. [link]
<!-- /count -->

**C. Leads with the idea**

<!-- count:linkedin-post-c target=2_to_3_sentences -->
Sentiment tells you how copy feels, and a style guide tells you whether it follows the rules. Neither tells you who it sounds like, and "one brand, one archetype" turns out to be too simple an answer. We ran the numbers on 37 brands and wrote up what we now do instead. [link]
<!-- /count -->

Recommended: **A**. It teases the finding and promises something to use, which is what the brief
asks of a caption. All three carry real counts, so the same caution applies: check them against
[measured-results.txt](measured-results.txt) on the day of posting.

---

### Reflection (5 Points)

**This reflection is about the writing choices only.** Nothing has been published, so there is no
audience response to reflect on. That part is **NOT DONE: needs a person**, after the piece has
been live for a while. **Word count: 149** (the brief asks for about 150).

<!-- count:reflection target=about_150 -->
**Choices.** The angle is a finding against our own plan: the reference sheet's archetype came out on top in 20 of 50 readings. A Sage brand earns trust by showing evidence that cuts against it, so the article opens there and states the limits before anyone asks. The structure is the Quest because it is true: a question, three obstacles, a working first version. The tone is plain and calm. The useful part, four habits, works without the product.

**Differently next time.** One brand carries the example. Two contrasting readings, one Single and one Confused, would show the labels better. The opening leans on a number; a single line of copy might pull a reader in faster. And a strategist should read the same pages first, so the piece compares the tool with a person.

**Next piece.** What a Confused reading looks like, and how to say it kindly.
<!-- /count -->

---

## On Using AI to Develop Your Stories

The brief says to bring your own raw material, use Claude to structure and sharpen it, and keep
three things for yourself: the specific details, the voice, and the decision about what is true and
meaningful.

**Disclosure.** Every draft in this folder was written by Claude (Claude Code, the model Fable 5.2)
on 30 November 2026, as a worked example. No person has edited them yet.

| The brief's division of work | What happened here |
|---|---|
| Raw material is yours | It came from the project: the requirements, the creative brief, Nina's customer journey, the survey of existing archetype material, and the Assignment 4 run. Nothing was added from outside except the catalog record for Mark and Pearson's book. |
| AI structures and sharpens | Claude chose the two frameworks, built the Quest arc and the five-point About page, and wrote every sentence. That is more than the brief intends. |
| Specific details are yours | The details are real and traceable (see the source table under The Article), but Claude picked which ones to use, including the Four Seasons example. |
| Authentic voice is yours | **NOT DONE: needs a person.** The voice here is the brand's documented Sage voice. The brief asks for "your own voice, not the voice you think a brand should have." Nina or Nik Bear Brown should rewrite the About page and the article in their own words before anything is published. |
| Deciding what is true and meaningful is yours | **NOT DONE: needs a person.** Each claim is sourced, but a person has to decide that this is the story the project wants to tell, and put a name on it. |

Prompts in the brief's style that would reproduce the structure from the same material:

```
Here are the facts about how Jung AI started and where it stands today: [paste the "How it works
today" and "Risks" sections of the requirements]. Help me structure them into a Quest arc: mission,
obstacles, goal. About 100 words. It should sound like a person, not a press release. Do not add
any fact I did not give you.
```

```
Here is my 100-word Quest story and the results of our first batch run: [paste both]. Help me
build a 600 to 800 word article on the same arc. Keep every number exactly as given, and say what
the numbers do not show.
```

---

## Latest project evidence (December 2026)

The article is grounded in the [50-request stage](measured-results.txt), not the 61-request rollout total or a validation study. The stage’s 20/50 top matches are agreement with Nina’s brand-level reference labels, and 50 readings include repeated pieces. Use [Assignment 4’s combined-stage analysis](../04-scale-and-intelligence/runs/analysis.json) if discussing repeatability across three readings. The [brand consistency diagram](../../docs/architecture/04-brand-consistency.svg) offers a follow-up story: a piece can sound like a brand’s published work while expressing an unexpected archetype. That is a research direction, not a result from the article’s data.

**Creative reference:** [Nina’s strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System). The [customer journey](../../docs/customer-story.md) is an illustration. The ready-to-paste drafts below were not published or changed by this update.

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Two Story Arcs (25) | Done | Two frameworks named at the top (The Quest, The Hero's Journey), 100 words each by `build.py`'s count. Story 1 is true. Story 2 is an illustration and carries its label. Voice is a draft voice until a person rewrites it. |
| Expanded Story / About Page (20) | Partly | 317 words, the five points mapped. **Putting it on a Substack About page, and making it a person's own voice, is NOT DONE: needs a person.** |
| Substack Setup & Consistency (10) | Partly | Name, tagline, description, sections, logo, banner, colors, welcome email and a consistency checklist are written and drawn. **Creating the publication, the subdomain, the theme settings and the side-by-side screenshot are NOT DONE: needs a person.** A drawn preview stands in for the screenshot. |
| Article (25) | Partly | Full draft, 760 words, Quest structure visible, real counts with their source file, a call to action. **Publishing it live is NOT DONE: needs a person.** The course-book chapter was not re-read here (the link returned an error). |
| Custom Visual (10) | Done | On-brand SVG with real scores, drawn by script, parses as XML. Export to PNG for Substack needs a person. Not made in Canva, Figma or Adobe Express. |
| Promotion & Reflection (10) | Partly | Three caption drafts and a 149-word reflection on the writing choices. **Posting on LinkedIn, the screenshot, and any reflection on real audience response are NOT DONE: needs a person.** |
| Single PDF named LastName_FirstName_Assignment10.pdf | NOT DONE: needs a person | Markdown and SVG by project rule. Someone exports it for Canvas if a PDF is required. |
| Clickable links to the publication and the article | NOT DONE: needs a person | They exist only after publishing. |
| AI use disclosed | Done | See the section above. The disclosure line is also at the foot of the article. |
