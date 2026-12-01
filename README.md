# Jung AI

**Archetype detection for brand copy. Know who your brand sounds like.**

[Strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System) ·
[Wireframes (Figma)](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design) ·
[Project page](https://www.humanitarians.ai/jung-ai) ·
[Figma boards](FIGMA-BOARDS.md)

Jung AI is a Humanitarians AI marketing project. The strategy and the wireframes are Nina's; this repo
is the written record of them and the place the build will live.

## What it does

You paste a piece of brand copy. Jung AI scores it against all 12 Jungian brand archetypes
(Innocent, Everyman, Hero, Rebel, Explorer, Sage, Magician, Lover, Jester, Caregiver, Creator, Ruler),
returns the top two with a confidence level each, and labels the result:

| Label | Meaning |
|---|---|
| **Single** | One archetype clearly leads. Readers get a consistent impression. |
| **Mixed** | Two archetypes share the lead. The copy pulls in two directions. |
| **Confused** | No archetype leads. The personality is fractured. |

It also shows which phrases signaled each archetype, and, if you said which archetype you intended,
whether the copy matches it.

```mermaid
flowchart LR
  A[Paste copy] --> B[Score against<br/>all 12 archetypes]
  B --> C[Top two archetypes<br/>with confidence]
  C --> D{Label}
  D --> S[Single]
  D --> M[Mixed]
  D --> X[Confused]
  S --> E[Compare with the<br/>archetype you intended]
  M --> E
  X --> E
```

## The problem it answers

Brands spend heavily defining a personality: Hero, Sage, Rebel. The copy they publish, more and more
of it written by AI, drifts away from that personality. Existing tools measure sentiment (positive,
negative, neutral) or enforce style rules (terminology, tone, grammar). None of them tells a brand
team who their copy sounds like, or warns them when the personality splits.

## Who it is for

Jung AI works for organizational brands and for personal brands. Every quiz and copy test starts
with one question, **Whose brand?**, answered *Me* or *My organization*. The answer changes the
wording, the copy types and the examples. The 12 archetypes, the scoring and the result format stay
the same.

- **Organizations:** brand managers, agency creative teams, content teams using AI. Copy types:
  website, ads, social posts, mission statement, email.
- **People:** students and job seekers, freelancers, consultants, executives. Copy types: LinkedIn
  headline and About section, résumé summary, portfolio bio, cover letter, social media.

Results describe how the writing presents a person, not who they are. Jung AI is not a personality
test. Personal copy is not saved by default.

## Where it stands (December 2026)

| Piece | State |
|---|---|
| Strategy: creative brief, requirements, archetype system, competitive analysis | Written (FigJam board) |
| v1 prototype | Works. An n8n workflow takes copy through a webhook, a language model scores it, results post to Slack and return as data. Runs locally, tested through PowerShell and Slack, no user interface. |
| v2 web interface | Designed as wireframes (5 site pages, 3 quiz screens, 6 tool screens). Not built. |
| Scoring prompts and reference copy | In the worked [collection](assignments/03-data-pipeline/) and [local scoring](assignments/04-scale-and-intelligence/) assignments. Reference labels are interpretations. |
| Worked implementations | n8n/Python for the local copy experiments and a locally checked [static site draft](assignments/09-digital-presence/). The company audit and corpus consistency remain proposed. |

```mermaid
flowchart LR
  subgraph v1[How it works today, v1]
    W[Brand copy<br/>sent to a webhook] --> N[n8n workflow]
    N --> L[Language model scores<br/>the copy against 12 archetypes]
    L --> R[Top archetype, second archetype,<br/>confidence, label]
    R --> SL[Posted to Slack]
    R --> D[Returned as data<br/>to the sender]
  end
```

## Architecture

![Jung AI system map: reported copy prototype and proposed company audit.](docs/architecture/01-system-map.svg)

[See all five architecture diagrams](docs/architecture/), including agent handoffs, how captions and images are read together, and corpus-grounded brand consistency.

## Agentic workflows

Each workflow has a folder in [agents/](agents/). Start with the [company social archetype audit](agents/company-social-archetype-audit/) for the proposed company-wide text and image analysis, or the [pasted-copy scorer](agents/pasted-copy-scorer/) for the reported v1 prototype.

## What is being built next (v2)

A simple web interface in two parts.

```mermaid
flowchart LR
  subgraph Quiz[Find your archetype quiz]
    Q1[Start:<br/>whose brand?] --> Q2[Five questions,<br/>one at a time] --> Q3[Result:<br/>top two archetypes]
  end
  subgraph Tool[Copy test]
    T1[Paste copy] --> T2[Analyzing] --> T3a[Single result]
    T2 --> T3b[Mixed result]
  end
  Q3 -- test your copy against it --> T1
  T3a --> REF[Archetype reference]
  T3b --> REF
```

## Roadmap

Every input returns the same result format: top two archetypes, confidence, the Single, Mixed or
Confused label, and the evidence behind it.

| Phase | Input |
|---|---|
| 1 | Copy, plus the Find your archetype quiz, for personal and organizational brands |
| 2 | Images: photos, illustrations, infographics; for personal brands, headshots and portfolio images |
| 3 | Visual identity: logo, colors, typefaces, layout, iconography |
| 4 | Video and sound, including music |

Jung AI is model-neutral. The scoring prompt and the reference data are the product; the language
model underneath can change as better models arrive.

The longer plan in the strategy board places Jung AI as the first working module of BrandMythos.ai,
a brand worldbuilding platform. Jung AI detects a brand's personality; BrandMythos helps a brand
build the world that personality lives in.

## What is in this repo

| File | What it holds |
|---|---|
| [docs/product-requirements.md](docs/product-requirements.md) | Requirements, success measures, scope, risks and open questions |
| [docs/creative-brief.md](docs/creative-brief.md) | Objective, target, insight, value proposition, tone |
| [docs/archetype-system.md](docs/archetype-system.md) | The 12 archetypes: core motivation, motto, example brands |
| [docs/competitive-analysis.md](docs/competitive-analysis.md) | What existing tools do and the gap Jung AI fills |
| [docs/wireframes.md](docs/wireframes.md) | Every screen in the Figma design file, described |
| [docs/customer-story.md](docs/customer-story.md) | Maya's story, the illustrative customer journey |
| [docs/agent-architecture.md](docs/agent-architecture.md) | The three-agent design (Pattern Extractor, Scorer, Voice Coach), the Rebel-first focus, and where it differs from the strategy board |
| [Suggested visualizations](visualizations/) | Choose a view for archetype mixes, changes over time, brand comparisons or source evidence. [Design notes](docs/visualizations.md) |
| [Nike and NASA archetype evidence pilot](visualizations/archetype-evidence/) | Dated text, reference mappings, and three views of how narrative mixes vary by genre and period |
| [docs/existing-material.md](docs/existing-material.md) | What the Branding and AI book, Madison and the films already hold: shadows for all 12, the five-input reading, where brand mappings disagree, and what is missing |
| [docs/consistency-second-axis.md](docs/consistency-second-axis.md) | Research notes: consistency as a second axis (does this sound like our other copy, or like another brand), with methods, validation and open decisions |
| [assignments/](assignments/) | Every INFO 7375 Branding and AI assignment worked with Jung AI as the project, including a pipeline that was built and run |
| [research/expert-mappings/](research/expert-mappings/) | 177 brand-to-archetype assignments transcribed from 12 published archetype wheels |
| [research/brand-breakdowns/](research/brand-breakdowns/) | Do the published mappings hold? Nike, NASA, Apple and Dove scored on their own text, by genre and over time, plus the published evidence |
| [research/blend-visualizations/](research/blend-visualizations/) | Ways to show a blend and its change over time: Nightingale roses, stacked shares, rank charts, dot-and-range, an interactive explorer |
| [figma/](figma/) | Rebuild every board on your own Figma: what to install, and one paste-ready prompt per board for the Figma connector |

The first six files in `docs/` were transcribed on 30 November 2026 from the two Figma files linked at the top.
The Figma files are the source; if they change, these files need updating.

## Open questions

From the requirements document:

- Archetypes are interpretive and experts do not always agree, so the scoring needs calibration
  against human judgment.
- Language models can return different results for the same input.
- Very short copy may not carry enough signal for a confident result.
- Larger enterprise tools could add an archetype layer.
- Name clearance: trademark attorney review before filing.
- Analyzing someone's own writing feels personal, so results must describe the writing, not the person.
- Still to be set: the character limit, the agreement target against expert brand strategists, the
  consistency target for repeated runs, and what happens to pasted text (the privacy answer).

## Credits

Strategy and design: Nina. Project lead: Nik Bear Brown, Humanitarians AI.
Applying Jung's archetypes to brands traces to Margaret Mark and Carol Pearson,
*The Hero and the Outlaw* (2001).

No license has been chosen yet. Until one is added, all rights are reserved.
