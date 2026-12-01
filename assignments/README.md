# Jung AI as the course project: every INFO 7375 assignment, worked

INFO 7375 Branding and AI (Fall 2026) runs two tracks: build a Madison framework tool (Assignments
1 to 6B and the midterm), then build a brand around it (Assignments 7 to 11 and the final). This
folder tracks every assignment with **Jung AI as the project**. A linked worked folder is available on GitHub; the remaining briefs have a handoff below.

Each published worked assignment has a `README.md` that follows the brief and ends with a rubric self-check. Its **Latest project evidence** section links the relevant new work without changing what was measured in the original exercise.

| # | Assignment | Folder |
|---|---|---|
| 1 | Course Introduction and Foundation Setup | [01-foundation-setup](01-foundation-setup/) |
| 2 | Plan Your Madison Project Like a Pro | [02-project-plan](02-project-plan/) |
| 3 | Build Your Data Pipeline | [03-data-pipeline](03-data-pipeline/) |
| 4 | Scale Your Thing and Add Intelligence | [04-scale-and-intelligence](04-scale-and-intelligence/) |
| 5 | The Conductor Brief | [Evidence handoff](#5-conductor-brief); worked folder not published |
| 6A | Wrap Your Tool | [Evidence handoff](#6a-wrap-your-tool); worked folder not published |
| 6B | Build the Recipe | [Evidence handoff](#6b-build-the-recipe); worked folder not published |
| Midterm | Present Your Madison Framework: Pitch Deck | [Evidence handoff](#midterm-pitch-deck); worked folder not published |
| 7 | Personal/Startup Brand Strategy and Madison Tool Naming | [07-brand-strategy-and-naming](07-brand-strategy-and-naming/) |
| 8 | Visual Identity and Website Wireframes | [08-visual-identity-and-wireframes](08-visual-identity-and-wireframes/) |
| 9 | Brand-Aligned Digital Presence | [09-digital-presence](09-digital-presence/) |
| 10 | Brand Storytelling on Your Own Platform | [10-brand-storytelling](10-brand-storytelling/) |
| 11 | Make It Yours | [Evidence handoff](#11-make-it-yours); worked folder not published |
| Final | Brand Portfolio Presentation | [Evidence handoff](#final-portfolio-presentation); worked folder not published |

## Ground rules for this worked example

1. **The brand is Jung AI, a startup/project brand, not a person.** Where a brief offers
   "personal or startup," the startup option is taken. Parts that only a real person can supply
   (a LinkedIn screenshot, a résumé, a dream job, a photo) are written as a marked placeholder that
   says what belongs there. Nobody's biography is invented.
2. **Nothing is made up.** No invented users, test sessions, quotes, statistics, screenshots,
   survey results, dates of work or performance numbers. A number appears only if it was measured
   here (and the folder holds the run that produced it) or it has a cited source.
3. **Parts that need a human or an outside account are marked `NOT DONE: needs a person`.** That
   covers user-testing sessions with real people, a live pitch, a recorded video, publishing to
   Substack or LinkedIn, deploying a public URL, and account setup. The preparation for each is
   done (script, test plan, draft, files ready to deploy).
4. **Things that can be built are built and run.** Workflows, configs, recipes and reports are real
   files in the folder, and anything described as run has its output saved next to it.
5. **Illustrative material is labeled illustrative.**

## Fixed decisions (the same in every assignment)

| Decision | Value |
|---|---|
| One sentence | Jung AI reads a piece of brand copy and tells you which of the 12 Jungian brand archetypes it sounds like, how sure it is, and whether the personality is single, mixed or confused. |
| Archetypes | All 12, scored on every run: Innocent, Everyman, Hero, Rebel, Explorer, Sage, Magician, Lover, Jester, Caregiver, Creator, Ruler. "Rebel" is the name used; note once that Mark and Pearson call it the Outlaw. |
| Score | Twelve independent alignment scores, 0 to 100, one per archetype. The top two are reported with confidence. |
| Label | **Single** (one archetype clearly leads), **Mixed** (two share the lead), **Confused** (none leads). |
| Blend | Nobody's copy is all one archetype. Results show the whole blend, not only the winner. |
| Who it is for | Organizations (brand managers, agency creative teams, content teams using AI) and people (students, job seekers, freelancers, executives). Every test starts with "Whose brand? Me / My organization." |
| Madison agents | **1. Pattern Extractor** finds the phrases that signal an archetype. **2. Archetype Scorer** turns the evidence into twelve scores, the top two, confidence and the label. **3. Voice Coach** compares the result with the intended archetype and flags the lines pulling away from it. It flags and explains; it does not rewrite copy (rewriting is out of scope for v2 and still an open question). |
| Model | Model-neutral. The scoring prompt and reference data are the product. Runs here use Claude Code headless (`claude -p`), never an API key. |
| What it is not | Not a sentiment tool, a style checker, a copy rewriter or a personality test. A result is evidence, not a verdict. |
| Tone | The Sage: clear, calm, evidence-based. Truthful, kind, no flattery. |
| Key thought | Know who your brand sounds like. |
| Bigger vision | Jung AI is the first module of BrandMythos.ai. |

Sources for all of this are in [`../docs/`](../docs/): the product requirements, creative brief,
archetype system, competitive analysis, wireframes, customer story, agent design, visualization
suggestions and the survey of existing archetype material.

## Figma boards

- [Nina’s strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System): source for strategy, requirements and archetype references.
- [Nina’s wireframes (Figma)](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design): source for the site and tool screens.
- [Architecture diagrams in GitHub](../docs/architecture/): five inline SVGs for the whole system, agent handoffs, multimodal analysis, corpus-based brand consistency, and the **tested local text workflow**.

These are existing project files, not a claim that individual Figma submission boards were created or updated. Verify sharing permissions before submitting Figma links.

## Evidence handoffs for unpublished assignments

The entries below route the existing evidence into the remaining briefs; they are not finished submissions. Do not count a local or proposed artifact as published, evaluated, or user-tested.

### 5. Conductor Brief

Use the [agent handoffs diagram](../docs/architecture/02-agent-handoffs.svg) for the proposed roles, stop conditions and human review. Use the [actual local workflow](../docs/architecture/05-tested-assignment-workflow.svg) and [Assignment 4 failure tests](04-scale-and-intelligence/tests/error-tests-output.txt) to distinguish what ran from controls still to build. Add the Conductor’s decisions and approval evidence when the brief is ready.

### 6A. Wrap Your Tool

Use [Nina’s interaction designs](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design), the [checked text workflow](04-scale-and-intelligence/workflow/workflow_v2.json), and [real output gallery](04-scale-and-intelligence/outputs/). The local static site in Assignment 9 does not prove a wrapper is connected. Record the wrapper’s own live/local test, error states, and screenshots in its folder before marking it complete.

### 6B. Build the Recipe

Start from the [input and handoff contract](02-project-plan/#the-data-schema-between-agents-hand-off-contract-v10), [scoring prompts](04-scale-and-intelligence/pipeline/prompts/), and [saved checks](04-scale-and-intelligence/runs/contract-check-output.txt). Require a separate rerun receipt for the recipe; do not describe the proposed [consistency workflow](../agents/brand-consistency-audit/) as a working recipe.

### Midterm. Pitch Deck

Use the [strategy board](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System), [system map](../docs/architecture/01-system-map.svg), [tested workflow](../docs/architecture/05-tested-assignment-workflow.svg), and [scale results](04-scale-and-intelligence/scale_test_results.md). Distinguish result delivery, reference agreement and run-to-run stability. Deck and presentation evidence belong in the eventual submission folder.

### 11. Make It Yours

Use the [visual identity baseline](08-visual-identity-and-wireframes/), [local site](09-digital-presence/site/), and [story drafts](10-brand-storytelling/drafts/). Add the author’s before-and-after choices, reasons, and validation for the revision. The current artifacts offer a baseline, not evidence of a completed personal redesign.

### Final. Portfolio Presentation

Use the [architecture gallery](../docs/architecture/), [output gallery](04-scale-and-intelligence/outputs/), [brand work](07-brand-strategy-and-naming/), [site and fact sheet](09-digital-presence/), and [story package](10-brand-storytelling/). Separate saved local evidence, the existing Figma references, and the proposed social/image and brand-consistency extensions. No public demo, formal evaluation, or final presentation is verified by this index.
