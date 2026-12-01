# Jung AI as the course project: every INFO 7375 assignment, worked

INFO 7375 Branding and AI (Fall 2026) runs two tracks: build a Madison framework tool (Assignments
1 to 6B and the midterm), then build a brand around it (Assignments 7 to 11 and the final). This
folder works every assignment with **Jung AI as the project**.

Each assignment has its own folder with a `README.md` that follows the parts of the brief in order
and ends with a rubric self-check: what is done, what is not, and why.

| # | Assignment | Folder |
|---|---|---|
| 1 | Course Introduction and Foundation Setup | [01-foundation-setup](01-foundation-setup/) |
| 2 | Plan Your Madison Project Like a Pro | [02-project-plan](02-project-plan/) |
| 3 | Build Your Data Pipeline | [03-data-pipeline](03-data-pipeline/) |
| 4 | Scale Your Thing and Add Intelligence | [04-scale-and-intelligence](04-scale-and-intelligence/) |
| 5 | The Conductor Brief | [05-conductor-brief](05-conductor-brief/) |
| 6A | Wrap Your Tool | [06a-wrap-your-tool](06a-wrap-your-tool/) |
| 6B | Build the Recipe | [06b-build-the-recipe](06b-build-the-recipe/) |
| Midterm | Present Your Madison Framework: Pitch Deck | [midterm-pitch-deck](midterm-pitch-deck/) |
| 7 | Personal/Startup Brand Strategy and Madison Tool Naming | [07-brand-strategy-and-naming](07-brand-strategy-and-naming/) |
| 8 | Visual Identity and Website Wireframes | [08-visual-identity-and-wireframes](08-visual-identity-and-wireframes/) |
| 9 | Brand-Aligned Digital Presence | [09-digital-presence](09-digital-presence/) |
| 10 | Brand Storytelling on Your Own Platform | [10-brand-storytelling](10-brand-storytelling/) |
| 11 | Make It Yours | [11-make-it-yours](11-make-it-yours/) |
| Final | Brand Portfolio Presentation | [final-portfolio-presentation](final-portfolio-presentation/) |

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

Most briefs ask for a Figma board. The boards are built from these folders; until they exist, each
README is laid out in board sections so it can be placed on a board as is.
