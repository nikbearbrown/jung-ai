# Assignment 5: The Conductor Brief

**Worked with Jung AI as the project. 100 points maximum. Board sections follow the brief in order.**

## Summary

- Jung AI in one sentence: it helps brand managers see which of 12 brand archetypes a piece of their copy sounds like, with the quoted phrases behind the answer, so they can catch copy that has drifted before it goes out.
- The data contract covers the three Assignment 3 sources: 77 home page, 71 App Store and 31 RSS records, 179 in all, each with a quality standard a person can check.
- "Good" and "bad" come from what the runs showed. The honest state: a label from one run is not stable. In Assignment 4 the label held on three runs for 5 of 12 texts, and the top archetype matched Nina's label for 15 of 37 brands.
- So the One Thing is not "the right label". It is showing the evidence: the quoted phrases behind all 12 scores, and how far the scores moved across three readings.
- Three competitors were read from their own home pages on 30 November 2026. No tool was signed into or tried. "Not advertised" is not "tested".

Files in this folder:

| File | What it is |
|---|---|
| `README.md` | This document, the brief in six parts |
| `checks/fetch_headings.py` | Reads three competitor home pages once each. Python standard library only. |
| `checks/competitor-headings.json` | What it saved on 30 November 2026: page title, description and headings for each site |

Where each number comes from:

| Number | File |
|---|---|
| 201 collected, 179 clean, 77 / 71 / 31 per source, reasons for the 22 dropped | `../03-data-pipeline/data/quality-report.json` |
| 15 of 37, 5 of 12, 8 of 12, 22.5 points, Creator on top for 9 of 37, Rebel and Innocent never, 11 results Confused because nothing reached 50 | `../04-scale-and-intelligence/runs/analysis.json` |
| 307 phrases kept and 2 dropped, 61 of 61 requests passed the contract check | `../04-scale-and-intelligence/runs/analysis.json` |
| Three-reading results quoted in Parts 4 and 5 | `../06a-wrap-your-tool/runs/` and `../06b-build-the-recipe/logs/run-log.md` |

---

## Core Requirements (80 Points) - "From Prototype to Strategy"

## Part 1: The Tool in One Sentence (12 points)

> **Jung AI helps brand managers see which of 12 brand archetypes a piece of their copy sounds like, with the quoted phrases behind the answer, so they can catch copy that has drifted from the voice they chose before it goes out.**

| The brief's blank | Filled in |
|---|---|
| [Tool name] | Jung AI |
| helps [specific user] | brand managers |
| [specific action] | see which of 12 brand archetypes a piece of their copy sounds like, with the quoted phrases behind the answer |
| so they can [specific outcome] | catch copy that has drifted from the voice they chose before it goes out |

Why it is worded this way:

- **It promises seeing, not fixing.** The tool does not rewrite copy. That is a fixed decision of the project.
- **It does not promise a correct label.** The measured agreement with one strategist is 15 of 37. The sentence promises the phrases, which the code checks word for word on every run.
- **"Catch" is about one draft, today.** It does not promise watching copy over time. Tracking over time is on the "Later" list in `../../docs/product-requirements.md`.
- **No technology in it.** No model, no agents, no workflow.

The project's longer fixed sentence stays in use where there is room: "Jung AI reads a piece of brand copy and tells you which of the 12 Jungian brand archetypes it sounds like, how sure it is, and whether the personality is single, mixed or confused." (`../README.md`).

**The read-aloud test is NOT DONE: needs a person.** The brief says to read the sentence to someone who has never heard of the project. Nobody has been asked.

---

## Part 2: The User and the Problem (16 points)

### Part A: The User and Their Situation (8 points)

| | |
|---|---|
| **Primary user** | A brand manager at an organization that has already chosen its brand archetype (for example Sage, or Rebel) and publishes a lot of copy. |
| **Their situation** | A draft is about to go out: a web page section, an ad, a social post, an email. More and more often an AI tool wrote the first version. They need to know whether it still sounds like the archetype the brand chose. |
| **What they are doing right now instead** | They read it themselves, or a senior colleague reads it and says "this does not sound like us". Or they ask a general chatbot "which archetype is this?". Or they rely on a style tool that checks terms, tone and grammar. |
| **Why that is not good enough** | The senior reader cannot read everything and often cannot say why a piece feels off. The chatbot gives one label, no evidence, and can give a different label on the next try. The style tool checks rules, and a rule is not a personality. The cost is review time, late rework, and a voice that changes from post to post. |

Two things to be plain about:

- **This profile comes from the project documents, not from interviews.** The user and the workarounds are in `../../docs/creative-brief.md`, `../../docs/product-requirements.md` and `../07-brand-strategy-and-naming/README.md`. No brand manager has been asked.
- **No size is put on the cost.** No time or money figure was measured, and no published figure was found that could be checked (`../02-project-plan/README.md`, Part 3).

The secondary user is a person writing about themselves: a student, job seeker, freelancer or executive. Every test starts with "Whose brand? Me / My organization."

### Part B: Three User Stories (8 points)

**Story 1, the core job:**
As a **brand manager**, I want **a draft scored against all 12 archetypes, with the top two, a Single, Mixed or Confused label and the phrases quoted from my copy** so that **I can see whether it still sounds like the archetype we chose, and say why, before it goes out.**

**Story 2, a secondary use case:**
As a **job seeker**, I want **to paste my LinkedIn About section and name the archetype I intend** so that **I can see whether my writing presents me the way I mean it to, without the tool judging who I am.**

**Story 3, the edge case or power user:**
As a **content lead who reviews many drafts a week**, I want **each piece read three times, with the lowest and highest score shown for every archetype** so that **I only act on results that hold, and I do not send a writer back to fix a line because of one unlucky run.**

Each story is something the tool does today:

| Story | Where it runs | Proof |
|---|---|---|
| 1 | Pattern Extractor and Archetype Scorer, `../04-scale-and-intelligence/pipeline/jung.py` | 61 runs, all passed the contract check |
| 2 | Voice Coach, with the "Me" track of the input check | `../06a-wrap-your-tool/runs/resp-03-personal-illustrative-with-intent.json` (the input is an illustrative text written for the test, not a real person's profile) |
| 3 | The three-readings step, `../06a-wrap-your-tool/app/engine.py` | Seven real three-reading results in `../06a-wrap-your-tool/runs/` and `../06b-build-the-recipe/logs/handoffs/` |

---

## Part 3: The Data Contract (12 points)

The tool needs two kinds of input. **Reference data** is the set of real brand copy it is tested against. That is the three Assignment 3 sources below. **Run-time input** is the copy a user pastes. Both are listed.

All three sources were collected once, on 30 November 2026, by the n8n workflow `jung-ai-collect-copy`. Each record is a short excerpt (120 words at most) with its URL. Whole pages are not stored.

### Data Source 1

| | |
|---|---|
| **Name** | Brand home pages |
| **What it is** | JSON Lines, one record per brand page. **84 collected, 77 verified.** Collected once. No refresh schedule is set. |
| **What it represents** | What a brand says about itself to every visitor, in its own words, on the day. It is the nearest thing to the copy a brand manager would paste. Each record also carries the archetype Nina's board gives that brand. |
| **How we know it is good** | A person can open any record and check six things: (1) it names a brand from Nina's board and one of the 12 archetypes; (2) it has an `https://` source URL that opens the brand's own site; (3) it has a fetch date in `YYYY-MM-DD` form; (4) the text is 20 to 120 words; (5) the text is English and is the brand speaking, not a cookie notice, a sign-in prompt or a block page; (6) no other record has the same text. |
| **Local path** | `data/verified/home_page` (in `../06b-build-the-recipe/`) |

Dropped: 7 of 84. Four under 20 words, two with no readable text, one that was template placeholders and failed the English check.

### Data Source 2

| | |
|---|---|
| **Name** | App Store listings (Apple iTunes Search API) |
| **What it is** | JSON Lines, one record per brand app. **75 collected, 71 verified.** Collected once. No refresh schedule is set. |
| **What it represents** | How a brand describes its own app. It is a second piece of brand-written copy, useful where the home page is blocked or thin. It tends to list features, so it says more about what the app does than who the brand is. |
| **How we know it is good** | The six checks above, plus one that only a person can do: (7) **the app's seller is the brand.** A name match is not proof. A person read all 75 seller names and ruled out 3 (a Lebanese TV station matched "MTV", a drive-in matched "TOMS", an events app matched "Dr. Martens"). |
| **Local path** | `data/verified/app_store` |

Dropped: 4 of 75. Three by the hand review, one not English.

### Data Source 3

| | |
|---|---|
| **Name** | RSS feeds (brand podcast feeds) |
| **What it is** | JSON Lines, one record per feed. **42 collected, 31 verified.** Collected once. No refresh schedule is set. |
| **What it represents** | How a brand describes its own show: the brand telling stories, not selling. It is a third voice for the same brand. |
| **How we know it is good** | The six checks above, plus: (7) **the show is published by the brand.** A person read the publisher and description of all 42 shows and ruled out 6 that were personal or third-party shows using a brand's name. The other publishers were checked by name and description only, which is not proof. |
| **Local path** | `data/verified/rss_feed` |

Dropped: 11 of 42. Six by the hand review, three not English, two under 20 words. This is the weakest source: about one record in four did not pass.

### The label on every record

| | |
|---|---|
| **Name** | Reference archetype (Nina's board), carried on every record above |
| **What it is** | One of 12 names per brand, for 96 brands. Source: `../../docs/archetype-system.md`. |
| **What it represents** | One strategist's reading of the brand as a whole, across years of work. It is a label to compare against. It is not the truth about a 100-word excerpt, and it is not the brand's own stated intent. |
| **How we know it is good** | It is one of the 12 names, spelled as in the fixed decisions. Whether it is *right* cannot be checked from this data. That needs several strategists labeling the same excerpts. **NOT DONE: needs a person.** |

### Run-time input: the copy a user pastes

| | |
|---|---|
| **Name** | Pasted copy, with "Whose brand?", the kind of copy and an optional intended archetype |
| **What it is** | Text typed into the form or sent to the webhook. Not stored. |
| **What it represents** | The draft the user wants read. |
| **How we know it is good** | At least 20 words and at most 5,000 characters. "Whose brand?" is Me or My organization. The kind of copy belongs to that choice. The intended archetype is one of the 12 or empty. Checked in code before any model call (`jung.new_handoff`). The 20 and the 5,000 are starting values and have not been tuned. |

**Totals:** 201 collected, 179 verified, 22 dropped (89.1%). 93 of 96 brands have at least one record. The verified folders were rebuilt and checked against the Assignment 3 set on 30 November 2026 (`../06b-build-the-recipe/data/verified/verification-summary.json`).

---

## Part 4: What Good Looks Like (12 points)

Four steps. Each statement is something a person can check at a gate.

### Step 1: Data ingestion

**Good looks like:** All three source files are present and open. Each holds at least 25 records as received (the last run gave 84, 75 and 42). Every record names its brand, its source URL and the day it was read. The collector's log shows which sites were skipped and why (the last run: 8 sites answered 403, 2 paths were disallowed by `robots.txt`).

### Step 2: Data validation (GIGO gate)

**Good looks like:** Every record that reaches `data/verified/` passes the checks in Part 3. Each source keeps at least 25 verified records (the last run: 77, 71, 31). No two records share a text. Every dropped record is listed with its reason. A person has read the seller and publisher names of any new app or podcast records.

### Step 3: AI processing / intelligence layer

**Good looks like:**

- All three readings finish.
- Every quoted phrase is in the copy word for word. The code checks this. In Assignment 4, 307 phrases were kept and 2 dropped.
- There are twelve whole-number scores from 0 to 100, and the result passes the independent contract check (61 of 61 did in Assignment 4).
- **The three readings agree on the top archetype and on the label.** That is what a result you can act on looks like. Example: The Economist excerpt scored Sage 88, 84 and 82 on three runs, Single each time.
- When a person reads the phrases, they can see why the top archetype was picked.

### Step 4: Final report or output

**Good looks like:** A brand manager who has never seen the project can read the label, the top two, all 12 scores and the quoted phrases, and can tell which lines to look at again. The page says how steady the reading was. Every number on the page equals the saved result. The wording describes the writing, not the person or the company. A Confused result is called Confused.

---

## Part 5: What Bad Looks Like (12 points)

### Step 1: Data ingestion

**Bad looks like:** A source file is missing, empty, or far smaller than last time. That means a site blocked the reader or an API changed. Or records arrive without a URL or a date, so nobody can check where the text came from.

**Response: Hard stop.** Test results built on a missing source would look complete and would not be. Do not disguise the reader to get past a block. Skip the site and log it.

### Step 2: Data validation (GIGO gate)

**Bad looks like:** Text that is not the brand's own voice gets through. This happened: 9 records were apps or podcasts that only shared a brand's name, and only a person reading the names caught them. Other signs: a cookie notice or block page as the "copy", another language (5 records), fewer than 20 words (6 records), or a source that loses more than about 30% of its records.

**Response: Hard stop** if a source falls under 25 verified records or any automatic check fails. **Flag for review** every time new app or podcast data arrives, because the publisher check needs a person. The 30% line is a starting value, not a tuned one.

### Step 3: AI processing

Three failure modes, all seen in real runs.

**(a) The label changes when the same text is read again.**
In Assignment 4 the same text kept its label on three runs for 5 of 12 texts and its top archetype for 8 of 12. Scores moved by a median of 22.5 points and by as much as 42. The 15-point line that separates the labels is thinner than that movement.

**Response: Flag for review, and never report a single reading alone.** Read the copy three times. Report the middle score for each archetype, and the lowest and highest. If the readings disagree on the top archetype or the label, the result is shown as "not steady: a leaning, not a result". This is built (`../06a-wrap-your-tool/app/engine.py`).

What it found so far, on seven real texts: four were steady and three were not. On one (a Four Seasons home page excerpt) the three readings put three different archetypes on top: Lover, Caregiver and Ruler. **Whether the middle of three readings is itself stable has not been measured.** That takes repeated sets of three, and it has not been run.

**(b) The tool leans toward some archetypes and away from others.**
Across 37 brands it put Creator on top for 9 and Explorer for 6. It never put Rebel or Innocent on top. The data cannot say whether the excerpts, the scoring prompt or the reference labels are the cause.

**Response: Flag for review.** Count the top archetype across every batch and show the count to a person. How lopsided is too lopsided has not been decided.

**(c) The model quotes a phrase that is not in the copy.**

**Response: Log and continue** for one dropped phrase (it happened twice in 61 runs). **Hard stop for that piece** if every phrase was invented, if the reply is not usable after one retry, or if the result fails the contract check. A result with made-up evidence must never reach a user.

### Step 4: Final report or output

**Bad looks like:** A label shown without its spread. A Confused result reworded until it no longer says Confused. Wording that judges a person ("you are a Sage") instead of the writing. Nina's label for a brand presented as the right answer for a 100-word excerpt. A percentage that sounds like accuracy.

**Response: Flag for review.** A person reads the report before it goes to a brand team. Nothing is sent until they have.

### One proposal still to reconcile

Another session's specs in `../../agents/` propose this rule: a weak or empty result reads **"insufficient evidence", not "Confused"**. It is not adopted here, because the fixed decisions define three labels. If it were adopted, it would change a lot: of the 16 Confused results in Assignment 4's first runs, 11 were Confused only because no archetype reached 50. Those 11 would read "insufficient evidence", and Confused would be left for the 5 cases where several archetypes were bunched together above 50. That is a decision for Nina and Nik Bear Brown.

A second direction is also open. `../../docs/consistency-second-axis.md` proposes a deterministic engine that compares a draft with a brand's own published copy. It would give the same output on every run by construction. Its decisions are open, and nothing here depends on it.

---

## Part 6: The One Thing (16 points)

### Part A: Competitive Evidence (8 points)

**How the evidence was gathered.** Each home page was fetched once on 30 November 2026 and its title, description and headings were saved (`checks/competitor-headings.json`). This builds on `../../docs/competitive-analysis.md` and `../07-brand-strategy-and-naming/checks/competitor-sites-checked.md`. No account was made and no tool was tried. So each "falls short" below is what the site **does not advertise**, not something tested and found missing. Recheck before quoting any of it in public.

**Competitor 1: Markup AI** (https://markup.ai/)

| | |
|---|---|
| **What they do well** | They sit inside the publishing flow and check AI-written content before it goes live. The home page presents content guardrails for brand, quality and whether AI systems can cite the content, with enterprise security. |
| **Where they fall short for our specific user** | The page talks about staying on brand against guidelines. It does not say which personality the copy sounds like. The word "archetype" does not appear anywhere in the page as served. |
| **Source** | Home page headings read on 30 November 2026, saved in `checks/competitor-headings.json`. Not tried. |

**Competitor 2: Jasper** (https://www.jasper.ai/)

| | |
|---|---|
| **What they do well** | They write the copy. The home page leads with AI agents for enterprise marketing, and one of its own questions is whether Jasper can keep brand voice consistent. |
| **Where they fall short for our specific user** | It is positioned as the writer, not the reader. A tool that writes in a voice the team sets does not, by its own description, read a finished draft and name the archetype it expresses. The word "archetype" does not appear in the page as served. |
| **Source** | Home page headings read on 30 November 2026, same file. Not tried. |

**Competitor 3: Branding5** (https://www.branding5.com/)

| | |
|---|---|
| **What they do well** | A brand strategy report in minutes. The process on the page is: share your brand details, the AI runs the strategy, you get a playbook. The page mentions archetypes, and it offers a "brand alignment" analysis that says whether marketing is on-brand. |
| **Where they fall short for our specific user** | The archetype comes from what you tell it about the brand at setup, as far as the page shows. The page does not describe scoring one draft against all 12, showing the phrases behind the scores, or labeling a mixed or confused voice. **This is the closest competitor and the least certain row.** The brand alignment analysis may read existing marketing. It was not tried. |
| **Source** | Home page headings read on 30 November 2026, same file. Not tried. |

**The gap all three share:**
None of the three advertises reading one piece of the user's own copy against all 12 archetypes and showing the evidence for the answer: the quoted phrases, the whole blend, and how much the answer moved when the text was read again. The guardrail checks rules. The writer writes. The strategy tool asks about the brand. This is a gap in what the sites claim. It may not be a gap in what the tools can do.

The user's real alternative is often not a product at all: a senior colleague's read, or a general chatbot. A chatbot gives one label with no evidence and no sign of how stable it is.

### Part B: The One Thing (8 points)

> **Jung AI is the only archetype check that shows a brand manager the quoted phrases behind all 12 scores, and how far those scores moved across three readings, without asking them to trust a single unexplained label.**

| The brief's blank | Filled in |
|---|---|
| the only [category] | archetype check |
| that [specific capability] | shows the quoted phrases behind all 12 scores, and how far those scores moved across three readings |
| for [specific user] | a brand manager |
| without [barrier] | asking them to trust a single unexplained label |

**"Only" has a limit.** It means: among the tools read for this brief, going by what their sites say. It was not tested against them.

**Why this matters to our user.** The Part 2 user has to act on the answer: send a draft back, or let it go. A bare label gives them nothing to say to the writer. Quoted phrases do: "these three lines are pulling toward Rebel". And the spread tells them when not to act. If three readings disagree, the honest answer is "this text does not lean clearly", and a manager who knows that will not ask for a rewrite because of one unlucky run.

**Why this is defensible, and where it is not.**

- **It is built on the tool's measured weakness, not around it.** The claim does not say the label is right or steady. The runs say it often is not. The claim says the tool shows its work and shows its doubt. That part is true today and is checked in code: every phrase must be in the copy word for word, and every result carries the range of its three readings.
- **A competitor could copy the display in a week.** That should be said plainly. Quoting phrases and reading three times is not hard to build.
- **What is harder to copy does not exist yet.** It would be (1) a set of real excerpts labeled by several strategists, with how often the strategists agree with each other, and (2) published repeat-run numbers on that set. The project has the 179 excerpts and one strategist's brand-level labels. The multi-strategist labels are **NOT DONE: needs a person**.
- **A larger tool could add an archetype layer.** The product requirements already list this as a risk.

So the position is defensible as honesty and evidence today. It becomes defensible as a measured result only after the calibration work.

**Checked against the brief's weak one-things:**

| Weak claim | This claim |
|---|---|
| "We use AI" | Does not mention it |
| "We are cheaper" | No price claim. No cost was measured as a bill. |
| "We are easier to use" | Not claimed. No user has tested it. |
| A feature list | One claim: it shows its evidence and its doubt |

---

## Where This Brief Goes Next

| Brief says | Where it went |
|---|---|
| Part 1 becomes the interface description | The heading and first paragraph of `../06a-wrap-your-tool/app/index.html` |
| Parts 4 and 5 define input validation and output formatting | The input checks and the "How steady is this reading?" panel in the app |
| Part 3 becomes `brand_config.json` | `../06b-build-the-recipe/brand_config.json`, `data_sources` |
| Parts 4 and 5 become phase gates | `../06b-build-the-recipe/brand_config.json`, `phase_gates`, and the recipe file |
| Part 6 is the positioning foundation | `../06a-wrap-your-tool/README.md`, Part 3, and Assignment 7 |

---

## Excellence Scale (20 points)

These points are comparative, so they cannot be claimed here. What exists: every part is filled in from measured runs and named files, the weak numbers are stated, and the sections feed one another (see the table above).

---

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Part 1: Tool in One Sentence (12) | Partly | Written in the brief's form, no jargon, real user and outcome. Reading it aloud to a stranger is NOT DONE: needs a person. |
| Part 2A: User and Situation (8) | Partly | All four blanks filled from the project documents. Not confirmed with a real brand manager. |
| Part 2B: Three User Stories (8) | Done | Standard format, real roles, each maps to code that ran |
| Part 3: Data Contract (12) | Done | All three Assignment 3 sources with real counts, plain meaning and checkable standards. The reference labels and the pasted copy are listed too. |
| Part 4: What Good Looks Like (12) | Done | Four steps, each checkable, with numbers from real runs |
| Part 5: What Bad Looks Like (12) | Done | Six failure modes across four steps, each with a trigger and a response. Two lines (30% and "too lopsided") are not tuned or not set. |
| Part 6A: Competitive Evidence (8) | Partly | Three competitors with URLs and saved page headings. No tool was tried, and no user reviews were read. |
| Part 6B: The One Thing (8) | Done | One claim, tied to the Part 2 user, with its limits stated |
| Excellence Scale (20) | Partly | Comparative. See above. |
| Checklist: all eight boxes | Done | See the rows above for the limits |
| Submit one PDF, `LastName_FirstName_A5_ConductorBrief.pdf` | NOT DONE: needs a person | This repository holds markdown only. A student exports this README under their own name. |
| Figma board | NOT DONE: needs a person | Each section above is laid out to be placed on a board as is |
| Proposal to reconcile: "insufficient evidence" in place of "Confused" for weak results | NOT DONE: needs a person | Described in Part 5. The decision belongs to Nina and Nik Bear Brown. |

### Sources read for this assignment

- `../README.md` (ground rules and fixed decisions)
- `../02-project-plan/README.md`, `../03-data-pipeline/README.md`, `../04-scale-and-intelligence/README.md` and the files they name
- `../../docs/product-requirements.md`, `competitive-analysis.md`, `creative-brief.md`, `wireframes.md`, `agent-architecture.md`, `consistency-second-axis.md`
- `../../agents/` (another session's workflow specs)
- `../07-brand-strategy-and-naming/README.md` and `checks/competitor-sites-checked.md`
- https://markup.ai/, https://www.jasper.ai/, https://www.branding5.com/ (home pages, read 30 November 2026)
