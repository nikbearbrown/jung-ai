# Assignment 9: Brand-Aligned Digital Presence, worked for Jung AI

**Summary.** Jung AI is treated here as a startup brand. A first version of the site is built as
six plain HTML pages on Nina's five wireframes, in the Assignment 8 palette and type, and checked
on a local server. Every text and background pair it uses was computed and passes WCAG AA; the
lowest is 6.39 : 1. A LinkedIn header, three brand visuals and a one-page fact sheet are drawn as
SVG by script. Deploying the site, WebAIM screenshots, AI-generated images and the two résumés are
**NOT DONE: needs a person**, and each has its preparation here.

```
python3 build.py        # draws every SVG, writes the contrast results, checks each SVG parses
python3 build_site.py   # writes the six HTML pages with one shared header and footer
python3 check_site.py   # serves site/ on a spare local port, checks every page and link, stops the server
```

| Board section | Files |
|---|---|
| [Website](#website-draft-25-points) | [`site/`](site/), [`site-check-output.txt`](site-check-output.txt) |
| [Accessibility check](#color-accessibility-check-5-points) | [`accessibility/contrast-results.md`](accessibility/contrast-results.md) |
| [LinkedIn header](#linkedin-header-first-version-10-points) | [`linkedin/`](linkedin/) |
| [Brand visuals](#ai-generated-brand-visuals-10-points) | [`visuals/`](visuals/) |
| [Résumés, and the fact sheet that stands in](#part-3-brand-aligned-professional-documents-30-points) | [`fact-sheet/`](fact-sheet/) |

The strategy and the wireframes are Nina's. The palette, typefaces, logo and chart rules are from
[Assignment 8](../08-visual-identity-and-wireframes/README.md) and are used without change. Drag
any SVG onto a Figma or FigJam canvas and it arrives as editable shapes and text.

---

## Part 1: Brand-Aligned Website, First Version (30 Points)

### Website Draft (25 Points)

**Built:** [`site/`](site/). Open [`site/index.html`](site/index.html) in a browser, or serve the
folder. Plain HTML and one stylesheet. No scripts, no trackers, no cookies, no build step: the
folder can be hosted as it is. (`build_site.py` only saves retyping the shared header and footer.)
Fonts come from Google Fonts with system fallbacks.

**Live website link: NOT DONE: needs a person.** Deploying is the owner's decision, and the hosting
account and domain belong to Nik Bear Brown. A project page already exists at
<https://www.humanitarians.ai/jung-ai>.

**One difference from the brief.** The brief asks for v0, Framer, Wix, Squarespace or another
AI-powered platform with the instructor's approval. This site was written by hand as static files,
so no account was opened and nothing was published. Assignment 8 recommended v0 on Vercel; these
files can be pasted into it or hosted on Vercel directly. Choosing the platform, and asking for
approval, needs a person.

#### The pages

| Page | File | Follows | What is on it |
|---|---|---|---|
| Home | [`index.html`](site/index.html) | Nina's Home | Headline "Know who your brand sounds like," three buttons, the video slot, three steps, the twelve with mottos. One addition: a short "Where things stand" notice. |
| What's an Archetype? | [`whats-an-archetype.html`](site/whats-an-archetype.html) | Nina's page, six sections in her order | Jung and the Mark and Pearson credit, three story cards, three levels, four example brands, why now. |
| The 12 Archetypes | [`archetypes.html`](site/archetypes.html) | Nina's page | Twelve cards with core motivation, motto and reference examples; the group filter; Single, Mixed or Confused. |
| Maya's Story | [`mayas-story.html`](site/mayas-story.html) | Nina's customer journey | Six stages. Labeled at the top as an illustrative story. No numbers. |
| How It Works | [`how-it-works.html`](site/how-it-works.html) | Nina's page | Four steps, what it is and isn't, what happens to your copy, four questions. |
| Not built yet | [`not-built-yet.html`](site/not-built-yet.html) | Not in the wireframes | Where "Try JungAI," "Find your archetype" and "Sample result" lead. It says plainly that none of them exists on the web, and what does exist. |

The words come from [`docs/`](../../docs/): the wireframe description, the product requirements,
the archetype system and the customer story.

#### Placeholders that stay placeholders

Each is shown on the page in a dashed box that begins "Placeholder:".

| Placeholder | Page | State |
|---|---|---|
| Video, "What is an archetype? 1:30," and its transcript | Home | Not recorded, not written |
| Illustration: Jung and the collective unconscious | What's an Archetype? | Not drawn. The style guide asks for a diagram, not a likeness. |
| Sources for "win on three levels" | What's an Archetype? | The headings are Nina's. The text under them states the idea only and says it is not evidence. |
| One line on the Jung, Mark and Pearson lineage | The 12 Archetypes | Not written |
| "Group by motivation" filter | The 12 Archetypes | Shown, switched off. No archetype is assigned to a group yet. |
| Two image slots | Maya's Story | Assumed in the wireframe redraw; nothing chosen |
| Privacy answer: is pasted text saved? | How It Works | To be decided with developer help before launch |
| Humanitarians AI / Northeastern credit | Footer | Wording not written |

#### How the brief's required sections map

| The brief asks for | Where it is | Status |
|---|---|---|
| Hero: brand name, value proposition, call to action | Home, first screen | Done |
| Projects/Products: at least 3, each with title, image, description | The 12 Archetypes (twelve cards, each with a position icon), and the three offerings on Not built yet: the copy test, the quiz, the sample result | Done as content. The three offerings are honestly marked "designed, not built" or "not designed yet." |
| About: company narrative | "Who made JungAI?" on How It Works (the true account), plus What's an Archetype? | Partly. It is one answer in a list, as in Nina's design. No About page exists. Assignment 10 writes the fuller story. |
| Contact: contact information and a clear action | Footer, "About and contact": a link to the project page | Partly. No contact form and no address: the project has not set one. |
| Responsive layout, tested on a phone | Rendered at 375 px wide in headless Chrome | Partly. Checked in a browser engine, not on a real phone. |
| Uses Assignment 8 assets; no blank boxes where the brand should live | Logo, palette, type, chart rules all applied | Done. The dashed boxes are named placeholders for content that does not exist. |

#### Accessibility in the markup

- `lang="en"` on every page; one `h1` per page; heading levels never skip.
- A "Skip to the main content" link is the first thing a keyboard reaches.
- Every control is a native link, button or `summary`, so all of it works from the keyboard. The
  questions on How It Works are `details` elements and need no script.
- Focus is visible: a 3 px Ink Blue outline on Paper and White, a Paper outline on the Ink footer.
- The current page is marked with `aria-current`, bold and an underline, so it does not rest on color.
- Links are underlined. Every image has alt text; decorative icons have empty alt text.
- Touch targets are at least 44 px tall. Motion is limited to a 0.12 s color change, and only when
  the reader has not asked for reduced motion.

#### How it was verified

1. **Fetched.** `check_site.py` served `site/` with `python3 -m http.server` on a spare localhost
   port, fetched all six pages and every local link, anchor, image and stylesheet they point to,
   and stopped the server. Result, saved in [`site-check-output.txt`](site-check-output.txt): six
   pages HTTP 200, `lang=en`, one `h1` each, every image with alt text, 25 distinct local URLs all
   HTTP 200, every `#anchor` found, no scripts, no inline styles. **All checks passed.**
2. **Looked at.** Each page was rendered in headless Chrome at 1280 px wide and inside a 375 px
   frame, and the screenshots were read. Nothing overflows at 375 px; the navigation wraps onto
   three rows and the twelve cards go two across, as in the phone proposal in Assignment 8.
3. **Not done.** Nobody tabbed through it by hand, used a screen reader, or opened it on a real
   phone. The two external links (Google Fonts and the project page) were listed, not fetched.
   Those checks **need a person.**

Two things a reviewer should know. The phone navigation wraps; it is not the menu button proposed
in Assignment 8, because that would need a script. And the name is written "Jung AI" in sentences
(the fixed decision) and "JungAI" on the buttons, as in the wireframes; that still needs settling.

---

### Color Accessibility Check (5 Points)

**Computed:** [`accessibility/contrast-results.md`](accessibility/contrast-results.md), written by
`build.py` with the WCAG relative-luminance formula. The script also reads every color out of the
site's CSS and HTML and confirms each one is a brand color, so the table cannot miss a pair.

| Foreground | Background | Ratio | AA | Where the site uses it |
|---|---|---|---|---|
| Ink `#1C1C1C` | Paper `#FAF7F2` | 15.95 : 1 | Pass | Body text and headings |
| Ink `#1C1C1C` | White `#FFFFFF` | 17.04 : 1 | Pass | Text on cards; secondary buttons |
| Stone `#5F5A54` | Paper `#FAF7F2` | **6.39 : 1** | Pass | Captions, placeholder notes. **The lowest text pair.** |
| Stone `#5F5A54` | White `#FFFFFF` | 6.82 : 1 | Pass | Mottos on cards; switched-off filter chips |
| Deep Red `#8C1D18` | Paper `#FAF7F2` | 8.53 : 1 | Pass | Section labels; the "AI" in the wordmark |
| Deep Red `#8C1D18` | White `#FFFFFF` | 9.11 : 1 | Pass | Labels on cards |
| White `#FFFFFF` | Deep Red `#8C1D18` | 9.11 : 1 | Pass | Primary button label |
| Ink Blue `#1F4E79` | Paper `#FAF7F2` | 8.11 : 1 | Pass | Links |
| Ink Blue `#1F4E79` | White `#FFFFFF` | 8.66 : 1 | Pass | Links on cards |
| White `#FFFFFF` | Ink `#1C1C1C` | 17.04 : 1 | Pass | Buttons on hover and focus; skip link |
| Paper `#FAF7F2` | Ink `#1C1C1C` | 15.95 : 1 | Pass | Footer text and links |
| Graphite `#8A877F` (shapes) | White `#FFFFFF` | 3.59 : 1 | Pass for shapes (3 : 1) | Dial ring on the position icons |
| Graphite `#8A877F` (shapes) | Paper `#FAF7F2` | 3.36 : 1 | Pass for shapes (3 : 1) | Chart shapes |

**Failing pairs: none.** Graphite is never used for text. Rule `#D9D6CF` (1.36 : 1 on Paper) is
used only for hairlines and card borders, which nothing depends on. The full file adds focus rings
and borders.

**WebAIM screenshots as a PDF: NOT DONE: needs a person.** A screenshot needs someone at a browser,
and this project keeps Markdown, not PDFs. The eleven text pairs to enter, each with a link that
opens the WebAIM checker with the pair filled in, are listed at the end of
[`contrast-results.md`](accessibility/contrast-results.md). WebAIM should show the same ratios.

---

## Part 2: Visual Brand Extensions (20 Points)

### LinkedIn Header, First Version (10 Points)

![LinkedIn header, 1584 by 396](linkedin/linkedin-header-1584x396.svg)

| File | Size | For |
|---|---|---|
| [`linkedin-header-1584x396.svg`](linkedin/linkedin-header-1584x396.svg) | 1584 × 396 | A personal profile background: the size in the brief |
| [`linkedin-header-1584x396-safe-area.svg`](linkedin/linkedin-header-1584x396-safe-area.svg) | 1584 × 396 | The same, with the kept-clear corner marked. Do not upload this one. |
| [`linkedin-company-cover-1512x256.svg`](linkedin/linkedin-company-cover-1512x256.svg) | 1512 × 256 | A company Page cover. Jung AI is a project, so a company Page is the likelier home. |
| [`linkedin-company-cover-1512x256-safe-area.svg`](linkedin/linkedin-company-cover-1512x256-safe-area.svg) | 1512 × 256 | The same, with the kept-clear corner marked |

![The corner kept clear for the profile photo](linkedin/linkedin-header-1584x396-safe-area.svg)

- **Brand system.** Paper ground, the lockup at top left, the key thought in the heading serif, one
  Deep Red rule, the wheel mark at right. Two typefaces, one accent.
- **Tagline.** "Know who your brand sounds like." and the descriptor "Archetype detection for brand
  copy." Twelve words in all.
- **Beside the profile picture.** The lower left corner is empty on purpose: the profile photo sits
  over it. The marked area (460 × 246 px) is **an estimate**. LinkedIn moves and resizes the photo
  by device, so check the real preview before saving.
- **Sizes.** 1584 × 396 is the brief's. 1512 × 256 for a company Page cover is from LinkedIn Help,
  ["Image specifications for your LinkedIn Pages"](https://www.linkedin.com/help/linkedin/answer/a563309),
  read 30 November 2026. The help link printed in the brief opened a page about event invitations,
  not banner sizes.

**Three things left for a person.** The brief asks for the header to be made with an AI tool; this
one is drawn by script, with no account and no credits. LinkedIn takes PNG or JPG, so the SVG needs
exporting, and the wordmark is live text that should be converted to outlines first. And uploading
it to a profile or Page, with the PDF the brief asks for, is **NOT DONE: needs a person.**

---

### AI-Generated Brand Visuals (10 Points)

**NOT DONE: needs a person.** Generating images spends credits, so none was generated. Three
ready-to-run prompts, with the art direction from the Assignment 8 mood board, are in
[`visuals/ai-image-prompts.md`](visuals/ai-image-prompts.md): the marked proof, the twelve-mark
dial, and the card catalog.

**What stands in for them: three visuals that are drawn, not AI-generated.** They are made by
`build.py`, adapted from [`visualizations/make_svgs.py`](../../visualizations/make_svgs.py) and
moved to the brand palette, as Assignment 8 recommended. All three are in use on the site.

| | Visual | On the site |
|---|---|---|
| 1 | [`01-three-labels-three-shapes.svg`](visuals/01-three-labels-three-shapes.svg) | The 12 Archetypes |
| 2 | [`02-intended-against-actual.svg`](visuals/02-intended-against-actual.svg) | How It Works |
| 3 | [`03-the-twelve.svg`](visuals/03-the-twelve.svg) | What's an Archetype? |

![Three labels, three shapes](visuals/01-three-labels-three-shapes.svg)

![What you meant, and what the copy says](visuals/02-intended-against-actual.svg)

![Twelve archetypes, twelve fixed positions](visuals/03-the-twelve.svg)

Why they read as one family: one ground, one serif for titles, the same twelve fixed positions, and
color used only to mark the top archetype (Deep Red, solid, "1st") and the second (Ink Blue,
dashed, "2nd"). The scores in visuals 1 and 2 are illustrative and each picture says so.

The small dials on the archetype cards are not the logo. The style guide forbids recoloring or
lengthening single spokes of the mark, so the cards use a separate dial with one pointer.

---

## Part 3: Brand-Aligned Professional Documents (30 Points)

### ATS-Friendly Resume, First Version (15 Points)

> **Placeholder. NOT DONE: needs a person.** A résumé belongs to a real person, and this worked
> example treats Jung AI as a startup brand. Nobody's work history is invented here. What belongs
> in this slot: one person's single-column résumé with keywords for their target roles, the brand's
> typefaces and one Deep Red rule, in PDF and Word.

**The startup equivalent, produced:**
[`fact-sheet/jung-ai-fact-sheet.md`](fact-sheet/jung-ai-fact-sheet.md). It follows the same rules
an ATS résumé does: one column, plain headings, no tables or images, a keywords block, and facts
only. Every line is from the project documents: what version 1 does, what version 2 will be, the
roadmap and the open questions. No Word or PDF copy is made (project rule: Markdown).

### Visually Designed Resume, First Version (15 Points)

> **Placeholder. NOT DONE: needs a person.** Same reason. What belongs here: the same person's
> designed résumé with their headshot, in the full visual system, scannable in six seconds. The
> Pinterest research the brief asks for was not done.

**The startup equivalent, produced:**

![Jung AI fact sheet, one page](fact-sheet/jung-ai-fact-sheet.svg)

[`fact-sheet/jung-ai-fact-sheet.svg`](fact-sheet/jung-ai-fact-sheet.svg), one US Letter page
(816 × 1056). Same facts as the plain version, in the full system: the lockup, the key thought as
the headline, two columns, Deep Red for what exists and what is designed, Ink Blue for the roadmap
and the open questions. The six-second scan: the headline, then the two red headings ("What works
today," "Designed, not built"). No headshot, because the brand is not a person; the wheel mark is
the brand image.

---

## Latest project evidence (December 2026)

The [locally checked static draft](site/) is separate from the existing [Humanitarians AI project page](https://www.humanitarians.ai/jung-ai). It does not establish a hosted deployment or a working scoring UI. For a future site update, the [system map](../../docs/architecture/01-system-map.svg) can explain what exists and what is proposed; the [tested text workflow](../../docs/architecture/05-tested-assignment-workflow.svg) can support the fact sheet without implying live social or image analysis. The [consistency diagram](../../docs/architecture/04-brand-consistency.svg) belongs under roadmap until a benchmark exists.

**Design references:** [Nina’s strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System) · [Nina’s wireframes (Figma)](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design). No site deploy, account upload or Figma edit was made for this evidence update.

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Website Draft (25): built with the brand assets, required sections, responsive | Partly | Six pages built and checked locally; logo, palette, type and chart rules applied. Written by hand, not on one of the brief's platforms. About and Contact are thin: one answer and one link. |
| Website Draft: live website link | NOT DONE: needs a person | Deploying is the owner's decision. A project page already exists at humanitarians.ai/jung-ai. |
| Website Draft: tested on a phone | Partly | Rendered at 375 px in headless Chrome. Not opened on a real phone; no keyboard or screen-reader pass by a person. |
| Color Accessibility Check (5): combinations meet AA | Done | Every pair the site uses is computed. Lowest text pair 6.39 : 1. No failing pair. |
| Color Accessibility Check: WebAIM screenshots in a PDF | NOT DONE: needs a person | The eleven pairs, with prefilled WebAIM links, are listed. |
| LinkedIn Header (10) | Partly | Drawn at 1584 × 396 in the brand system with the tagline and a clear corner for the photo, plus a 1512 × 256 company cover. Not made with an AI tool; not exported to PNG; not uploaded. |
| AI Brand Visuals (10) | NOT DONE: needs a person | It spends image credits. Three prompts are ready. Three drawn visuals stand in and are labeled as drawn. |
| ATS Resume (15) | NOT DONE: needs a person | A résumé is a real person's. The plain-text fact sheet is the startup equivalent. |
| Visual Resume (15) | NOT DONE: needs a person | Same. The designed one-page fact sheet is the startup equivalent. |
| PDF and Word deliverables | NOT DONE: needs a person | Markdown, HTML, CSS and SVG by project rule. Someone exports them if Canvas requires it. |
| Quality / portfolio score (20) | Not assessed | It is a ranking against classmates and cannot be self-scored. |
