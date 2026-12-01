# Assignment 1: Course Introduction & Foundation Setup

**Worked with Jung AI as the project. 25 points. Board sections follow the brief in order.**

## Summary

- The core of this assignment is the Madison proposal in Part 2. It is written in full for Jung AI.
- Jung AI is a project brand, not a person. The personal parts (introduction card, self-ratings,
  LinkedIn screenshot, account screenshots) are marked placeholders that say what belongs there.
- Where a project-level version makes sense, it is done: the skills the project needs, four open
  job postings read on 30 November 2026, three areas to strengthen, and four semester goals.
- Nothing here is a measured result. Six items need a person and are listed in the rubric
  self-check at the end.

How to read the placeholders: a block that starts with **PLACEHOLDER (needs a person)** is not
filled in on purpose. It lists exactly what a student puts there.

---

## Part 1: Course Onboarding (10 points)

### A. Professional Introduction (5 points)

> **PLACEHOLDER (needs a person).** A visual introduction card belongs here, 3 to 5 sentences in
> total, with:
>
> 1. Current background and experience
> 2. Career aspirations, a 2 to 3 year vision
> 3. Why you are interested in AI and branding
> 4. One unique perspective or skill you bring
> 5. 3 to 5 skills or technologies, each written with the full term and the short form, for
>    example "Machine Learning (ML)"
> 6. A professional photo or avatar
>
> Nobody's biography is written here, because Jung AI is not a person and none is invented.

**Project-level equivalent: the Jung AI introduction card**

| Card field | Jung AI |
|---|---|
| What it is | Jung AI reads a piece of brand copy and tells you which of the 12 Jungian brand archetypes it sounds like, how sure it is, and whether the personality is single, mixed or confused. |
| Where it stands | A v1 prototype works as a local n8n workflow with no user interface. The v2 web interface is designed as wireframes and not built. |
| Where it is going | The first module of BrandMythos.ai. Copy first, then images, visual identity, video and sound. |
| Why AI and branding | Brands define a personality, then publish copy, more and more of it written by AI, that drifts away from it. Existing tools measure sentiment or style rules. They do not say who the copy sounds like. |
| What is different about it | It scores all 12 archetypes on every run and shows the whole blend, with the phrases behind each score. A result is evidence, not a verdict. |
| Tone | The Sage: clear, calm, evidence-based. Truthful, kind, no flattery. |
| Key thought | Know who your brand sounds like. |
| Who is behind it | Strategy and design: Nina. Project lead: Nik Bear Brown, Humanitarians AI. |

The 12 archetypes: Innocent, Everyman, Hero, Rebel, Explorer, Sage, Magician, Lover, Jester,
Caregiver, Creator, Ruler. Jung AI says "Rebel". Mark and Pearson, who first applied the archetypes
to brands in *The Hero and the Outlaw* (2001), call it the Outlaw.

### B. Skills & Development Goals Inventory (5 points)

#### Current skills (rate yourself 1 to 5)

> **PLACEHOLDER (needs a person).** Four self-ratings belong here, each from 1 (no experience) to
> 5 (advanced, could mentor others), shown as a chart:
>
> - AI Tools (ChatGPT, Claude, Midjourney and others)
> - Design & Branding (visual design, brand strategy)
> - Technical Skills (programming, web development, data)
> - Professional Skills (writing, presentation, project management)
>
> A project cannot rate itself, so no numbers are given.

**Project-level equivalent: what Jung AI needs, and what exists today**

No ratings. Each row says what the project needs and what the repo holds on 30 November 2026.

| Skill area | What the project needs | What exists today |
|---|---|---|
| AI tools | A scoring prompt for 12 archetypes, structured JSON output, repeat-run checks | A v1 prompt runs inside the local n8n workflow. The prompt and reference data are not in the repo yet. |
| Design and branding | Archetype theory, a trait table for all 12, result screens people can read | Strategy board, creative brief, example brands for all 12, wireframes for 14 screens. No trait table for all 12 yet. |
| Technical | n8n workflow building, webhooks, JSON hand-offs between agents, a small web interface | One n8n workflow (v1). No code in the repo. No web interface built. |
| Professional | Plain-language result wording, calibration with expert strategists, a privacy answer for pasted text | Requirements and open questions are written. Calibration targets are not set. |

```mermaid
flowchart LR
  subgraph Have[Exists today]
    H1[Strategy and brief]
    H2[12 archetypes with example brands]
    H3[v1 n8n workflow, local]
    H4[Wireframes]
  end
  subgraph Need[Still needed]
    N1[Trait table for all 12]
    N2[Scoring prompt in the repo]
    N3[Three agents with JSON hand-offs]
    N4[Calibration against strategists]
    N5[Web interface]
  end
  Have --> Need
```

#### Market awareness: job postings

The brief asks for 3 to 5 postings in the target field. The field used here is the one Jung AI sits
in: marketing work that builds AI agents and automation, and brand strategy work that uses AI.

Four postings were opened and read on 30 November 2026. Each page loaded and showed an apply
button. Two of the four show no posting date, so "open" means only that the page was live on that
day. Check each link again before putting it on a board.

| # | Company and exact title | Location | Posting date shown | Link |
|---|---|---|---|---|
| 1 | Bookipi Group, "AI Automation Specialist" | Remote | Not shown | https://bookipi.com/jobs/ai-automation-specialist/ |
| 2 | COMPRINT TECH-SOLUTIONS, "AI Marketing Automation Specialist" | Mumbai, part-time | Not shown | https://comprinttechsolutions.keka.com/careers/jobdetails/134260 |
| 3 | SEO Meetup, "Marketing Engineer" | New York City, in office | "1 month ago" | https://wellfound.com/jobs/4814807-marketing-engineer |
| 4 | Vovi, "Strategy and Content Lead" | London, hybrid | 13 November 2026 | https://apply.workable.com/vovi/jobs/view/77BE1C952C.md |

Two more postings came up in the search and were **not used because they are closed**: Dust,
"Brand and Content Strategist" (page says it no longer accepts applications) and Snoika,
"Marketing Automation and AI Engineer" (page says the ad is no longer active).

**Which skills appear most often (count out of the 4 open postings)**

| Skill | Postings that ask for it | Count |
|---|---|---|
| Building AI agents or putting language models into the work | 1, 2, 3, 4 | 4 of 4 |
| n8n, named | 1, 2, 3 | 3 of 4 |
| Marketing knowledge (funnels, marketing data, customer experience) | 1, 2, 3 | 3 of 4 |
| Webhooks and APIs | 1, 3 | 2 of 4 |
| Clear writing and communication | 1, 4 | 2 of 4 |
| Claude, named (Claude Code in 2; the studio runs on Claude in 4) | 2, 4 | 2 of 4 |
| Writing in a client's brand voice | 4 | 1 of 4 |

- **Technical requirements seen:** complex n8n workflows; workflow logic, triggers, webhooks, APIs
  and data transformation; language models inside workflows; multi-agent orchestration; live data
  from ad and analytics platforms.
- **Soft skills seen:** clear written and verbal communication; turning business needs into
  technical solutions; attention to reliability; confidence with senior clients and the judgment to
  push back.
- **Trends seen in these four pages:** agents that talk to each other, a human approval step on
  automated content, MCP connections to business data, and content written to be quoted by AI
  search. Four postings are a small sample. This is what these pages say, not a market study.

> **PLACEHOLDER (needs a person).** A student should replace or extend this table with postings in
> their own target field, and note which listed skills they already have.

#### Three areas to strengthen this semester

> **PLACEHOLDER (needs a person).** Three personal areas belong here, each with 2 to 3 sentences on
> why it matters for the student's own career goals.

**Project-level equivalent: three areas Jung AI needs to strengthen**

| Area | Why it matters for the project |
|---|---|
| **1. Reference data for all 12 archetypes** | The scoring prompt needs a trait table: desire, fear, voice markers, and lines that do and do not sound like each archetype. Today only the Ruler has a full profile. Without the table, the Pattern Extractor has nothing fixed to check phrases against. |
| **2. Calibration and repeat-run checks** | Archetypes are interpretive and experts do not always agree. Language models can also return different results for the same copy. The project needs a labeled set of copy and a way to measure agreement and consistency before any score is trusted. |
| **3. Multi-agent workflow building in n8n** | v1 is one workflow with one model call. The Madison design is three agents that pass JSON to each other. Three of the four postings above name n8n, and all four ask for AI agent or language model work, so this is also the skill the market asks for most. |

**Deliverable for the board:** the "what the project needs" table, the postings table with the
skill counts, and the three areas.

---

## Part 2: Madison Framework Exploration (5 points)

### What Madison is (from the repository, read 30 November 2026)

[Humanitariansai/Madison](https://github.com/Humanitariansai/Madison) is an open-source,
agent-based AI marketing intelligence framework under the MIT license. Its README describes five
agent layers under an orchestration layer:

| Layer | Job, in the README's terms |
|---|---|
| Intelligence | Gather and analyze data on market dynamics and consumer sentiment |
| Content | Create and distribute marketing material with a consistent brand voice |
| Research | Survey analysis and synthetic personas |
| Experience | AI concierge and customer journey work |
| Performance | Measure and optimize outcomes |

The repository holds n8n workflows for these layers (`n8n-workflows/`, `Content_Agent_full_workflow.json`),
an Intelligence Agent with a sentiment analysis script, MarketMind, SurveyAnalysis and
SyntheticPersonas. The README names "Brand Voice Personalization" as a key project. It also
describes a link to the Popper framework, which checks claims against evidence.

A GitHub code search of the repository on 30 November 2026 returned no file that mentions
"archetype". That is the gap this project fills.

### Where Jung AI fits

```mermaid
flowchart LR
  subgraph Madison[Madison agent layers]
    I[Intelligence agents<br/>sentiment, trends]
    C[Content agents<br/>write in a brand voice]
    R[Research agents]
    E[Experience agents]
    P[Performance agents]
  end
  C -- copy --> J
  subgraph J[Jung AI, the new component]
    A1[1. Pattern Extractor] --> A2[2. Archetype Scorer] --> A3[3. Voice Coach]
  end
  J -- which archetype it sounds like,<br/>and the lines pulling away --> C
  I -. sentiment says how it feels .-> X[Brand team]
  J -. archetype says who it sounds like .-> X
```

### The proposal (150 to 200 words)

> **Project: Jung AI, an archetype reader for the Madison framework**
>
> I will design and build a three-agent workflow that reads a piece of brand copy and reports which
> of the 12 Jungian brand archetypes it sounds like. The Pattern Extractor finds the phrases that
> signal an archetype. The Archetype Scorer turns that evidence into twelve scores from 0 to 100,
> names the top two with confidence, and labels the result Single, Mixed or Confused. The Voice
> Coach compares the result with the archetype the brand intended and flags the lines pulling away
> from it.
>
> Madison already has content agents that write in a brand voice and intelligence agents that
> measure sentiment. It has no agent that checks which personality the copy expresses. Jung AI adds
> that check. Every score points back to the phrases behind it, so a result is evidence, not a
> verdict.
>
> The project will demonstrate multi-agent design, structured JSON hand-offs, n8n workflow
> building, prompt writing, and evaluation against human judgment.
>
> Brand managers, agencies and content teams using AI can run it before copy goes live. People can
> run it on a LinkedIn profile or résumé summary.

Word count: 179 without the heading line, 189 with it (counted with `wc -w`).

### The four questions, answered one line each

| Question in the brief | Answer |
|---|---|
| What will you work on? | A three-agent archetype reader: Pattern Extractor, Archetype Scorer, Voice Coach. |
| Why is this valuable to the framework? | Madison measures sentiment and writes in a brand voice. Nothing in it checks which archetype the copy expresses. |
| What skills will you gain or demonstrate? | Multi-agent design, JSON hand-offs, n8n, prompt writing, evaluation against human judgment. |
| How might this apply to real marketing and branding challenges? | A check before copy goes live, for brand teams and for people writing their own profiles. |

### How to describe it professionally (action verbs)

- Designed a three-agent workflow that scores brand copy against 12 Jungian archetypes.
- Defined a JSON hand-off contract between the agents.
- Built the workflow in n8n. *(Use this line only after Assignment 3 builds it.)*

**Deliverable for the board:** the proposal block, the fit diagram, and the four-question table.

---

## Part 3: Personal Brand Baseline & Goals (5 points)

### Current state assessment

> **PLACEHOLDER (needs a person).** This section needs:
>
> 1. A screenshot of the student's current LinkedIn profile
> 2. A note of any existing portfolio or personal website
> 3. The student's current professional story in 2 to 4 sentences
> 4. Areas for enhancement on that profile
>
> No profile, screenshot or personal story is made up here.

**Project-level equivalent: the Jung AI baseline on 30 November 2026**

| Item | State |
|---|---|
| Public presence | A project page at https://www.humanitarians.ai/jung-ai, a FigJam strategy board and a Figma wireframe file (links in the project README). No screenshot is included here. A person needs to capture one. |
| Portfolio | The repo holds the written strategy: requirements, creative brief, archetype system, competitive analysis, wireframes, agent design. No code and no scoring prompt yet. |
| The story, in 4 sentences | Brands define a personality, then publish copy that drifts away from it. Existing tools measure sentiment or style rules, not who the copy sounds like. Jung AI scores copy against all 12 archetypes, shows the top two with confidence, and labels the result Single, Mixed or Confused. A v1 prototype works locally and the v2 interface is designed but not built. |
| Areas for enhancement | No trait table for all 12 archetypes. No labeled example copy to test against. Board and book disagree on some brand mappings (Apple, Pixar, Oatly). Calibration and consistency targets are not set. No privacy answer for pasted text yet. No license chosen. |

### Professional standards awareness

The brief lists four standards. Each applies to a project as well as a person.

| Standard in the brief | What it means for Jung AI |
|---|---|
| Résumés must work for people and for ATS systems | Jung AI's own results must work for people and for machines: a plain-language explanation on screen, and the same result as clean JSON for workflows. |
| Portfolios should be creative and show technical skill | The portfolio piece is the working workflow plus the evidence behind each score, not only the design files. |
| Consistent presence across platforms | The one-sentence description, the 12 archetype names and the three labels are fixed and used the same way in the repo, the boards and the project page. |
| Keywords from job postings should match real experience | The postings in Part 1B name n8n, AI agents, webhooks and APIs. The project should claim those words only for work that has been built and run. |

> **PLACEHOLDER (needs a person).** A student should add one line on how the keywords in their own
> target postings line up with their own experience.

### Semester goals (1 to 2 sentences each)

> **PLACEHOLDER (needs a person).** The Brand Goal and the Network Goal are personal in the brief.
> A student writes their own. The four below are the project's.

| Goal | For Jung AI |
|---|---|
| **Technical Goal** | Contribute a three-agent archetype reader to Madison: Pattern Extractor, Archetype Scorer and Voice Coach, running as one n8n workflow with a fixed JSON hand-off. |
| **Brand Goal** | Give Jung AI a brand that sounds like the Sage it claims to be, and test the project's own copy with the tool as proof. |
| **Portfolio Goal** | A working copy test with saved runs that anyone can read: the copy, the twelve scores, the label and the phrases behind them. |
| **Network Goal** | Reach brand strategists willing to label copy by archetype, so results can be checked against human judgment. Reach Madison contributors who can review the workflow. |

**Deliverable for the board:** the baseline table, the standards table, and the four goals.

---

## Part 4: Essential Tools Setup (5 points)

> **PLACEHOLDER (needs a person).** This section needs one screenshot per account, with the same
> professional username on each:
>
> | Group | Account | Screenshot shows |
> |---|---|---|
> | Design & Development | Figma (free), joined to the class workspace | The workspace with the student's name |
> | Design & Development | Adobe Creative Cloud (free for Northeastern students) | The signed-in apps page |
> | Design & Development | GitHub | The profile page |
> | Professional Platforms | LinkedIn with a custom URL (linkedin.com/in/yourname) | The profile with the custom URL visible |
> | Professional Platforms | Jobscan.co (free) | The signed-in dashboard |
> | Professional Platforms | An AI assistant (ChatGPT or Claude) | The signed-in home screen |
> | Recommended | Canva | The signed-in home screen |
> | Recommended | A portfolio platform (Vercel v0, Framer AI, WIX or a personal site) | The project or site list |
>
> Account setup is not done here. No account was created for this worked example and no
> screenshot was taken.

**Project-level equivalent: the tools the Jung AI project uses**

This table lists what the project documents say is in use. It is not a setup confirmation.

| Tool | Used for | Evidence |
|---|---|---|
| Figma and FigJam | Strategy board and wireframes | Both files are linked at the top of the project README |
| n8n | The v1 workflow and the Madison build | Described in the product requirements. The workflow file is not in the repo yet. |
| GitHub | Madison lives at Humanitariansai/Madison, where the contribution would go | Madison repository read on 30 November 2026 |
| Claude Code, headless (`claude -p`) | Model runs for this worked example. No API key is used. | Fixed decision in `assignments/README.md` |
| Slack | Where v1 posts results | Described in the product requirements |

**Deliverable for the board:** the account screenshots (needs a person) and the project tools table.

---

## Latest project evidence (December 2026)

The original course proposal is now backed by a [collected text dataset](../03-data-pipeline/data/quality-report.json), a [local copy scorer with recorded runs](../04-scale-and-intelligence/runs/analysis.json), and a [local static website draft](../09-digital-presence/site/). These are project artifacts, not substitutes for personal onboarding evidence. The most important new skill gap is **evaluation**: valid output is not the same as a stable archetype judgment. Use the [system map](../../docs/architecture/01-system-map.svg) to show the two product paths and the [assignment runtime diagram](../../docs/architecture/05-tested-assignment-workflow.svg) to show what actually ran.

**Board references:** [Nina’s strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System) · [Nina’s wireframes (Figma)](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design). These source files do not replace the required student submission board or personal screenshots.

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Professional Introduction (5) | NOT DONE: needs a person | A personal card with a photo cannot be written for a project. The Jung AI introduction card is done as the project equivalent. |
| Skills Inventory & Goals (5): self-ratings 1 to 5 | NOT DONE: needs a person | A project cannot rate itself. A needs-and-have table is given with no ratings. |
| Skills Inventory & Goals (5): 3 to 5 job postings | Done | Four postings read on 30 November 2026, each with a URL that loaded. Two show no posting date, so check the links again before use. |
| Skills Inventory & Goals (5): 3 areas to strengthen with reasons | Partly | Done for the project. The personal version with career reasons needs a person. |
| Madison Framework Proposal (5) | Done | 179 words, grounded in the Madison README and repository contents. |
| Personal Baseline & Goals (5): LinkedIn screenshot, portfolio note, personal story | NOT DONE: needs a person | No profile or screenshot is invented. The project baseline is written. |
| Personal Baseline & Goals (5): four semester goals | Partly | All four are written for the project. The personal Brand and Network goals need a person. |
| Tools Setup (5): accounts and screenshots | NOT DONE: needs a person | No account was created and no screenshot taken. The checklist of what to capture is written. |
| Submission: single Figma board, shareable link, PDF export | NOT DONE: needs a person | This README is laid out in board sections. Building the board and exporting it needs a Figma account. The course material rule here is markdown, so no PDF is made. |

### Sources read for this assignment

- Madison README and file list: https://github.com/Humanitariansai/Madison (read with `gh` on 30 November 2026)
- Madison n8n workflow index: `n8n-workflows/Readme.md` in the same repository
- The four job posting pages linked in Part 1B (read 30 November 2026)
- Jung AI project documents in `../../docs/`
