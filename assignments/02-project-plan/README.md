# Assignment 2: "Plan Your Madison Project Like a Pro"

**Worked with Jung AI as the project. 100 points maximum. Board sections follow the brief in order.**

## Summary

- Part 3 (the PRD) and Part 4 (the architecture) are complete for Jung AI: problem, solution, three
  user stories, success metrics as targets to be measured, edge cases, three agents, one n8n
  workflow and a fixed JSON hand-off.
- Parts 1 and 2 hinge on a real job posting. One real posting is cited with its URL, read on
  30 November 2026. The personal parts (why this role, what I have) are marked placeholders.
- No industry statistic is used. None was found with a source that could be checked, so the PRD
  says a sourced figure is still needed.
- The hand-off contract is version 1.0. An example file and a checker sit next to this README, and
  the checker was run on the example (output saved in `check-output.txt`).

Files in this folder:

| File | What it is |
|---|---|
| `README.md` | This document |
| `handoff-example.json` | One complete hand-off object. The values are illustrative, not a model run. |
| `check_handoff.py` | Checks a hand-off file against the contract rules in Part 4 |
| `check-output.txt` | Output of the checker on the example: `PASS` |

---

## Part 1: What Do I Want to Be When I Grow Up? (10 points)

**"Pick a Lane"**

Jung AI is a project, not a person, so it has no dream job. The posting below is real and was read
on 30 November 2026. It was picked because it asks for what the Jung AI build teaches. Whether it
is the right lane for a given student is that student's call.

| Item | Value |
|---|---|
| Company + exact title | **Bookipi Group, "AI Automation Specialist"** |
| Link to posting | https://bookipi.com/jobs/ai-automation-specialist/ |
| Read on | 30 November 2026. The page loaded with an application form and no closed notice. It shows no posting date, so check it again before use. |
| Location and type | Remote, full time |
| Top 3 technical requirements (quoted from the posting) | 1. "Proven hands-on experience building complex workflows in n8n." 2. "Strong understanding of workflow logic, triggers, webhooks, APIs, and data transformation." 3. "Experience integrating AI or large language models into workflows for analysis, summarisation, or content generation." |
| One sentence: why this role? | **PLACEHOLDER (needs a person).** One sentence in the student's own words. The project-level reason: the role is marketing automation with n8n and AI agents, which is what Jung AI is built from. |

A brand-side alternative, also read on 30 November 2026: Vovi, "Strategy and Content Lead"
(London, posted 13 November 2026), https://apply.workable.com/vovi/jobs/view/77BE1C952C.md. It asks
for brand strategy and writing "in each client's voice" with AI tools in daily use. It lists no
technical stack to build against, so the Bookipi posting is the one used.

> **Excellence item, NOT DONE: needs a person.** The brief asks for the hiring manager's LinkedIn
> and background. The posting names no hiring manager, and none is guessed here. A student should
> look this up while signed in to LinkedIn and add the team structure and any recent company
> initiatives they can source.

---

## Part 2: Gap Analysis (20 points)

**"What's Between You and That Job?"**

The brief's second column is "I Have". That is personal, so it is a placeholder. A project column
is added: what the Jung AI project holds on 30 November 2026.

| They Want (Bookipi posting) | I Have | What the Jung AI project has today | Gap to Fill | Madison Could Help By... |
|---|---|---|---|---|
| Complex workflows in n8n | PLACEHOLDER (needs a person) | One v1 n8n workflow: webhook in, one model call, result to Slack | A multi-step workflow with branches and error paths | Building the three-agent Jung AI workflow in n8n, with an input check and a failure path |
| Workflow logic, triggers, webhooks, APIs and data transformation | PLACEHOLDER (needs a person) | A webhook trigger. No defined data format between steps. | A data contract and code that checks it | Defining the JSON hand-off between Pattern Extractor, Archetype Scorer and Voice Coach, and validating it in a Code node |
| AI or language models inside workflows, for analysis | PLACEHOLDER (needs a person) | A single scoring prompt, not yet in the repo | Prompts that return structured output every time | Writing three agent prompts that each return one JSON block, and rejecting output that does not fit |
| "Design prompt logic, chaining, and decision flows that deliver consistent and useful outputs" (from the responsibilities) | PLACEHOLDER (needs a person) | No repeat-run check | A way to measure consistency | Running the same copy several times and recording whether the top archetype and label hold |
| Familiarity with marketing data and reporting in a SaaS setting | PLACEHOLDER (needs a person) | Brand strategy documents. No marketing data. | Reporting on real marketing output | Later Madison work: scoring batches of posts and reporting drift over time (out of scope for the MVP) |

**Tech stack research.** The posting itself names n8n and GA4, and mentions webhooks, APIs, CRMs,
data warehouses and advertising platforms without naming products. That is all that could be
verified. No other claim about Bookipi's stack is made.

**Industry context from other open postings** (read 30 November 2026, see Assignment 1 Part 1B):
three of four postings in this field name n8n, and all four ask for AI agent or language model
work. Four postings are a small sample.

> **PLACEHOLDER (needs a person).** Fill the "I Have" column honestly, and adjust "Gap to Fill" to
> the distance between that column and the first one.

---

## Part 3: Your PRD (Product Requirements Document) (40 points)

**"Write Like a Product Manager"**

### Problem Statement (10 pts)

**What specific problem?** A brand picks a personality: Hero, Sage, Rebel. The copy it publishes,
more and more of it written by AI, drifts away from that personality one post at a time. Existing
tools measure sentiment (positive, negative, neutral) or enforce style rules (terms, tone,
grammar). None tells the team who the copy sounds like, or warns them when the personality splits.

For the role in Part 1 the problem takes a concrete form. A marketing team that automates content
with AI agents produces more copy than anyone can read closely. The posting asks for agents that
"deliver consistent and useful outputs". Nothing in an ordinary workflow checks whether the brand's
personality stayed consistent.

**Who experiences it?**

| Who | How it shows up |
|---|---|
| Brand managers | The defined archetype holds on the website and breaks in social posts and emails |
| Agency creative teams | Work goes to the client and the client says "this doesn't sound like us" |
| Content teams using AI | Generated copy is on message and off personality, and no check catches it |
| People (students, job seekers, freelancers, executives) | A LinkedIn About section or résumé summary presents them differently from how they mean to come across |

**What is the cost of not solving it?**

- Review time. Someone has to read copy for personality by hand, or nobody does.
- Rework. Copy that sounds wrong is caught late, by the client or after it is live.
- A weaker brand. A personality that changes from post to post gives readers no steady impression.

**A sourced figure is still needed.** No statistic on the size of this cost is given here, because
none was found with a source that could be checked. The brief's own example quotes a percentage
with no source, and it is not reused. Before this PRD goes on a board, find one published study on
brand consistency, read it, and cite it with a link, or leave the number out.

### Proposed Solution (10 pts)

**The Madison-powered approach.** Three Madison agents run in one n8n workflow. You send a piece of
copy. You get back twelve scores, the top two archetypes with confidence, a Single, Mixed or
Confused label, and the phrases behind the result.

```mermaid
flowchart LR
  IN[Copy + whose brand +<br/>copy type + intended archetype] --> A1
  A1[1. Pattern Extractor<br/>finds the phrases that<br/>signal an archetype] --> A2
  A2[2. Archetype Scorer<br/>twelve scores, top two,<br/>confidence, label] --> A3
  A3[3. Voice Coach<br/>compares with the intended<br/>archetype, flags lines] --> OUT[One JSON result]
```

| Label | Meaning |
|---|---|
| **Single** | One archetype clearly leads |
| **Mixed** | Two archetypes share the lead |
| **Confused** | No archetype leads |

Nobody's copy is all one archetype, so the result shows the whole blend, not only the winner.

**Why Madison vs. other solutions?**

| Option | What it does | Why it is not enough |
|---|---|---|
| One prompt to a chat model | Returns a label on request | No evidence trail, no fixed format, no repeatable workflow |
| Guardrail and style tools | Check terms, tone and grammar against rules | By their public positioning they do not name an archetype. This is a reading of their sites, not a test of the tools. |
| Archetype quizzes and finders | Help a brand choose an archetype once | They ask what you think you are. They do not read the copy you publish. |
| **Madison agents** | Three small agents with one job each, joined in n8n | Each step can be read, tested and replaced on its own |

Three reasons Madison fits:

1. **It is built from agent layers joined in n8n.** The Madison repository already holds n8n
   workflows for its Intelligence and Content layers. Jung AI uses the same pattern, so it can sit
   next to them.
2. **It fills a gap in the framework.** Madison has content agents that write in a brand voice and
   an intelligence agent that measures sentiment. A code search of the repository on 30 November
   2026 found no file that mentions "archetype".
3. **It matches Madison's stance on evidence.** The Madison README describes a link to the Popper
   framework, which checks claims against evidence. Jung AI shows the phrases behind every score. A
   result is evidence, not a verdict.

**What makes this technically interesting?**

- **Evidence first, then a score.** The Extractor must quote phrases word for word from the copy.
  The workflow rejects any phrase that is not in the copy. The Scorer works from that evidence.
- **Twelve independent scores.** Each archetype gets its own 0 to 100 score. They do not have to
  add up to 100, so a blend shows as a blend.
- **The label comes from a written rule, not from the model.** A Code node ranks the scores and
  applies the rule. The same scores always give the same label.
- **Model-neutral.** The prompts and the reference data are the product. Runs for this worked
  example use Claude Code headless (`claude -p`), with no API key. The model step can be swapped.

**Tools this will integrate:** n8n (Webhook, If, Execute Command, Code and Respond to Webhook
nodes), Claude Code headless as the model runner, and JSON as the format between agents. Details
are in Part 4.

### User Stories (10 pts)

1. **As a brand manager, I want** every piece of copy scored against all 12 archetypes with the
   top two and a Single, Mixed or Confused label **so that** I can see whether it still sounds like
   the archetype we chose before it goes live.
2. **As a content lead on a team that writes with AI, I want** to see the exact phrases that
   signaled each archetype **so that** I can tell which lines are pulling the copy off personality
   and decide what to change myself.
3. **As a job seeker, I want** to paste my LinkedIn About section and name the archetype I intend
   **so that** I can see whether my writing presents me the way I mean it to, without the tool
   judging who I am.

Each story maps to one agent:

| Story | Agent that delivers it | Field in the result |
|---|---|---|
| 1 | Archetype Scorer | `scorer.scores`, `scorer.top_two`, `scorer.label` |
| 2 | Pattern Extractor | `extractor.evidence` |
| 3 | Voice Coach | `coach.match`, `coach.flagged_phrases` |

### Success Metrics (10 pts)

**Every number below is a target to be measured. Nothing has been measured yet.** The product
requirements say the agreement and consistency targets are "to be set". The figures here are
proposed starting targets for Nina and Nik Bear Brown to confirm or change.

| What improves | Proposed target (to be measured) | How it would be measured |
|---|---|---|
| Agreement with expert strategists | Jung AI's top archetype matches the majority pick of three brand strategists on 70% or more of a labeled set | Build a set of real brand copy. Three strategists label each piece without seeing the tool's result. Compare. Also record how often the strategists agree with each other, since that is the ceiling. |
| Consistency across repeat runs | Same top archetype and same label in 9 of 10 pieces when each piece is run five times | Run each piece in the set five times. Count the pieces where all five runs agree. |
| Evidence is real | 100% of evidence phrases appear word for word in the copy | Checked by the workflow on every run. A run that fails is rejected, so this is enforced, not sampled. |
| Output fits the contract | 100% of finished runs pass `check_handoff.py` or return a clear error | Run the checker on every saved result |
| A result can be understood without help | 4 of 5 first-time users can say in their own words what their label means | Short sessions with real users. Needs people. |
| Time to a result | Under 60 seconds for copy up to the character limit | Time each run in n8n's execution log |

**Time saved, errors reduced, cost cut.** These are the right questions and there is no honest
number for them yet. To get one: time a strategist reading a batch of copy for archetype by hand,
then time the same batch through the workflow, and report both. Until that is done, no saving is
claimed.

### Edge Cases and Failure Modes

| Case | What goes wrong | What the workflow does |
|---|---|---|
| Very short copy | Too little signal for a confident result | An If node stops the run before any model call and returns `status: "too_short"`. Starting minimum: 20 words. To be set properly. |
| Very long copy | Slow run, or the model loses the thread | Reject above the character limit. The limit is still to be set. Starting value for the MVP: 5,000 characters. |
| The model invents a phrase | Evidence that is not in the copy | The Code node drops any phrase that is not a word-for-word match. If none are left, the run returns `status: "error"`. |
| The model returns text that is not valid JSON | The next agent cannot read it | The Code node fails the parse and returns `status: "error"` with the agent's name. One retry is a later addition. |
| The same copy scores differently on a second run | People stop trusting the result | Measured by the consistency metric. Confidence is reported as low, medium or high, not as a precise number. |
| No intended archetype given | The Voice Coach has nothing to compare with | `coach.match` is `"not_checked"` and no phrases are flagged |
| Copy that is not brand copy (a recipe, code, a legal notice) | Scores that mean nothing | Expected result is low scores and a Confused label. The explanation says the copy carried little archetype signal. |
| Sarcasm or a quoted competitor line | A phrase is tagged with the wrong archetype | Known limit. The evidence list lets a reader see and discount it. |
| Copy in another language | Unreliable scores | English only in v2. Other languages are out of scope. |
| Personal copy | Analysing someone's writing feels personal | Results describe the writing, not the person. Personal copy is not saved by default. The MVP stores nothing. |
| Special characters in the copy reach a shell command | A broken or unsafe command | The Code node base64-encodes the copy before the Execute Command node runs. Raw copy is never placed in the command line. |
| Shadow drift (a Sage turning preachy, a Hero turning arrogant) | The archetype is right and the tone has soured | Not detected. The labels catch a move toward a different archetype, not an archetype going sour. Stated as a limit. |
| Copy is one input of five | Tagline, visuals, refusals, customer treatment and crisis behaviour also carry the archetype | The result says it reads the copy only |

---

## Part 4: Technical Architecture (30 points)

**"Show How It Works"**

### The Madison Agent Design (15 pts)

| Agent | Specific job | Takes in | Adds to the hand-off |
|---|---|---|---|
| **Agent 1: Pattern Extractor** | Finds the phrases that signal an archetype. Quotes each phrase word for word, tags it with one of the 12 archetypes, names the marker (for example "anti-authority positioning") and rates its strength 1 to 3. It does not score. | `input` | `extractor` |
| **Agent 2: Archetype Scorer** | Turns the evidence into twelve independent scores from 0 to 100. A fixed rule then picks the top two, sets confidence and applies the Single, Mixed or Confused label. | `input`, `extractor` | `scorer` |
| **Agent 3: Voice Coach** | Compares the result with the intended archetype and flags the lines pulling away from it, each with a reason. It flags and explains. It does not rewrite copy. | `input`, `extractor`, `scorer` | `coach` |

**How they communicate.** One JSON object travels down the line. Each agent reads the blocks before
it and adds one block of its own. No agent edits an earlier block.

```mermaid
sequenceDiagram
  participant U as Sender
  participant X as 1. Pattern Extractor
  participant S as 2. Archetype Scorer
  participant V as 3. Voice Coach
  U->>X: input (copy, whose_brand, copy_type, intended_archetype)
  X->>S: input + extractor (evidence phrases with archetype tags)
  S->>V: input + extractor + scorer (12 scores, top two, confidence, label)
  V->>U: input + extractor + scorer + coach (match, flagged phrases with reasons)
```

#### The data schema between agents (hand-off contract v1.0)

This is the one format every later assignment uses. The example is in `handoff-example.json`.
**The values are illustrative. They were written by hand to show the format and are not a model run.**

```json
{
  "schema_version": "1.0",
  "run_id": "example-0001",
  "status": "ok",
  "error": null,
  "input": {
    "copy": "Rules were made by people who never had to follow them. We read the research so you don't have to guess.",
    "whose_brand": "organization",
    "copy_type": "website",
    "intended_archetype": "Sage"
  },
  "extractor": {
    "word_count": 21,
    "enough_signal": true,
    "evidence": [
      {
        "id": "e1",
        "phrase": "Rules were made by people who never had to follow them",
        "archetype": "Rebel",
        "marker": "anti-authority positioning",
        "strength": 3
      },
      {
        "id": "e2",
        "phrase": "We read the research so you don't have to guess",
        "archetype": "Sage",
        "marker": "expertise shared with the reader",
        "strength": 2
      }
    ]
  },
  "scorer": {
    "scores": {
      "Innocent": 5,
      "Everyman": 20,
      "Hero": 10,
      "Rebel": 62,
      "Explorer": 8,
      "Sage": 58,
      "Magician": 5,
      "Lover": 0,
      "Jester": 12,
      "Caregiver": 15,
      "Creator": 5,
      "Ruler": 5
    },
    "top_two": [
      { "archetype": "Rebel", "score": 62, "confidence": "medium" },
      { "archetype": "Sage", "score": 58, "confidence": "medium" }
    ],
    "label": "Mixed",
    "label_reason": "Rebel and Sage are 4 points apart and both are well ahead of the third archetype."
  },
  "coach": {
    "intended_archetype": "Sage",
    "match": "partial",
    "flagged_phrases": [
      {
        "evidence_id": "e1",
        "phrase": "Rules were made by people who never had to follow them",
        "pulls_toward": "Rebel",
        "reason": "Attacks authority instead of explaining. That is a Rebel signal, not a Sage one."
      }
    ],
    "summary": "The copy reads as Rebel and Sage together. One line pulls away from the intended Sage."
  }
}
```

**Field rules**

| Field | Type | Allowed values |
|---|---|---|
| `schema_version` | string | `"1.0"` |
| `run_id` | string | Any unique id for the run |
| `status` | string | `"ok"`, `"too_short"`, `"error"` |
| `error` | string or null | Null when `status` is `"ok"`. Otherwise one plain sentence naming the step that failed. |
| `input.copy` | string | The copy as sent, unchanged |
| `input.whose_brand` | string | `"me"`, `"organization"` |
| `input.copy_type` | string | For `"me"`: `linkedin_headline`, `linkedin_about`, `resume_summary`, `portfolio_bio`, `cover_letter`, `social_post`. For `"organization"`: `website`, `ad`, `social_post`, `mission_statement`, `email`. |
| `input.intended_archetype` | string or null | One of the 12 names, or null if not given |
| `extractor.word_count` | integer | Words in `input.copy` |
| `extractor.enough_signal` | boolean | False when the copy is under the minimum length |
| `extractor.evidence[].id` | string | `e1`, `e2`, and so on |
| `extractor.evidence[].phrase` | string | Must appear word for word in `input.copy` |
| `extractor.evidence[].archetype` | string | One of the 12 names |
| `extractor.evidence[].marker` | string | A short name for the signal |
| `extractor.evidence[].strength` | integer | 1 (weak), 2, 3 (strong) |
| `scorer.scores` | object | All 12 names, always in this order: Innocent, Everyman, Hero, Rebel, Explorer, Sage, Magician, Lover, Jester, Caregiver, Creator, Ruler. Each a whole number from 0 to 100. Independent: they need not add up to 100. |
| `scorer.top_two[]` | array of 2 | The two highest scores, highest first. Each has `archetype`, `score` and `confidence`. |
| `scorer.top_two[].confidence` | string | `"low"`, `"medium"`, `"high"` |
| `scorer.label` | string | `"Single"`, `"Mixed"`, `"Confused"` |
| `scorer.label_reason` | string | One plain sentence |
| `coach.intended_archetype` | string or null | Repeats `input.intended_archetype` |
| `coach.match` | string | `"match"`, `"partial"`, `"mismatch"`, `"not_checked"` |
| `coach.flagged_phrases[]` | array | Each has `evidence_id`, `phrase`, `pulls_toward` (one of the 12, never the intended one) and `reason`. Empty when nothing is flagged. |
| `coach.summary` | string | One or two plain sentences |

The name is always "Rebel" in the data. Mark and Pearson call this archetype the Outlaw.

**Starting rules (not calibrated).** These rules are written down so the label is repeatable. The
numbers are first guesses. They change once results are compared with strategists' judgments.

Let the three highest scores be first, second and third.

| Output | Rule |
|---|---|
| Label **Single** | first is 50 or more, and first leads second by 15 or more |
| Label **Mixed** | first is 50 or more, first leads second by less than 15, and second leads third by 15 or more |
| Label **Confused** | anything else |
| Confidence **high** | the archetype's score is 70 or more and it has 3 or more evidence phrases |
| Confidence **medium** | the score is 50 or more and it has at least 1 evidence phrase |
| Confidence **low** | anything else |
| Match **match** | the intended archetype is first and the label is Single |
| Match **partial** | the intended archetype is in the top two, but the case above does not hold |
| Match **mismatch** | the intended archetype is not in the top two |
| Match **not_checked** | no intended archetype was given |

`check_handoff.py` applies these rules to a hand-off file. It was run on the example and printed
`PASS` (saved in `check-output.txt`). That shows the example fits the contract. It says nothing
about how well Jung AI scores copy.

### The MVP Scope (15 pts)

**What gets built in Week 3: the ONE workflow in n8n.** Name: `jung-ai-copy-test`. One webhook
takes one piece of copy and returns one hand-off object.

**The five node types**

| # | n8n node (type name) | Used for | Times used |
|---|---|---|---|
| 1 | **Webhook** (`n8n-nodes-base.webhook`) | Receives the POST with `copy`, `whose_brand`, `copy_type`, `intended_archetype`. Set to respond through the Respond to Webhook node. | 1 |
| 2 | **Code** (`n8n-nodes-base.code`) | Checks the input, counts words, builds the hand-off object and base64-encodes it. Later: parses each agent's output, drops phrases that are not in the copy, ranks the scores and applies the label rule. | 3 |
| 3 | **If** (`n8n-nodes-base.if`) | Is there enough copy? If not, skip the agents and answer `too_short`. | 1 |
| 4 | **Execute Command** (`n8n-nodes-base.executeCommand`) | Runs one agent: `claude -p` with that agent's prompt file, the hand-off object piped in. One node per agent. | 3 |
| 5 | **Respond to Webhook** (`n8n-nodes-base.respondToWebhook`) | Sends the finished hand-off object back to the sender | 1 |

Five node types, nine nodes on the canvas. The brief asks for 3 to 5 nodes. The count is higher
because each agent is its own node, which is the point of the design. A smaller version would fold
the three agents into one command and lose the visible hand-offs.

All five were checked against the n8n documentation on 30 November 2026. Two facts from the
Execute Command page matter: the node is not available on n8n Cloud, and it is disabled by default
from n8n 2.0. The MVP runs on a local, self-hosted n8n (as v1 does), and the node has to be turned
on there.

If a builder uses an API key and not Claude Code, the three Execute Command nodes can be swapped
for n8n's **Basic LLM Chain** with a **Structured Output Parser**. The hand-off contract stays the
same. That swap is not part of this worked example, which uses no API key.

**The workflow**

```mermaid
flowchart TD
  W[Webhook<br/>POST /jung-ai-copy-test] --> C1[Code: check input,<br/>build hand-off, encode]
  C1 --> IF{If: enough copy?}
  IF -- no --> R[Respond to Webhook<br/>status too_short]
  IF -- yes --> E1[Execute Command:<br/>Pattern Extractor]
  E1 --> E2[Execute Command:<br/>Archetype Scorer]
  E2 --> C2[Code: verify phrases,<br/>rank, confidence, label]
  C2 --> E3[Execute Command:<br/>Voice Coach]
  E3 --> C3[Code: verify flags,<br/>assemble result]
  C3 --> R2[Respond to Webhook<br/>full hand-off object]
```

**Input → process → output**

```mermaid
flowchart LR
  subgraph Input
    I1[copy]
    I2[whose_brand]
    I3[copy_type]
    I4[intended_archetype, optional]
  end
  subgraph Process
    P1[Extract evidence] --> P2[Score 12 archetypes] --> P3[Rank and label by rule] --> P4[Compare with intent, flag lines]
  end
  subgraph Output
    O1[12 scores]
    O2[top two with confidence]
    O3[Single, Mixed or Confused]
    O4[evidence phrases]
    O5[match and flagged phrases]
  end
  Input --> Process --> Output
```

| Stage | Detail |
|---|---|
| **Input** | A JSON POST: `{"copy": "...", "whose_brand": "organization", "copy_type": "website", "intended_archetype": "Sage"}` |
| **Process** | Check length. Extractor quotes phrases and tags them. Scorer gives twelve scores. A Code node ranks them, sets confidence and applies the label rule. Voice Coach compares with the intended archetype and flags lines. |
| **Output** | The hand-off object above, returned to the sender as JSON |

**What will NOT be built in the MVP**

| Not built | Why |
|---|---|
| A web interface | The v2 wireframes exist. The MVP is the workflow behind them, tested with a POST request. |
| The Find your archetype quiz | Separate feature. Not needed to test copy. |
| Rewriting copy | Out of scope for v2 and still an open question. The Voice Coach flags and explains only. |
| Calibration against strategists | Needs a labeled set and real strategists. The label thresholds stay as starting rules. |
| A full trait table for all 12 archetypes | The MVP prompts use the core motivation and motto from the archetype system. The full table is its own piece of work. |
| Saving results, accounts, history | Out of scope for v2. Nothing is stored, which also keeps personal copy unsaved. |
| Batch runs and tracking over time | Listed under "Later" in the requirements |
| Slack posting | v1 does this. The MVP returns JSON only, to keep to one path. |
| Retry when the model returns bad output | The MVP returns a clear error. One retry is a later addition. |
| Images, visual identity, video, sound | Roadmap Phases 2 to 4 |
| Languages other than English | Out of scope for v2 |
| Shadow drift detection | Not in the design yet |

---

## Latest project evidence (December 2026)

![Worked Assignments 3 and 4: source collection, data cleaning, copy scoring, contract checks and saved reports.](../../docs/architecture/05-tested-assignment-workflow.svg)

**The v1.0 contract progressed from a fixture to recorded evidence.** [Assignment 3](../03-data-pipeline/) supplies collected copy; [Assignment 4](../04-scale-and-intelligence/) supplies a separate n8n copy workflow, checked handoffs, and samples. All 61 saved scale-test responses passed the contract check. Only 4 of 12 repeated texts kept both the top archetype and the label across three runs; that is below the original consistency target, which called for five runs. The design-basis PRD and handoff example below remain historical.

**Roadmap, not the tested MVP:** [post-level collector handoff](../../docs/architecture/02-agent-handoffs.svg), [caption and image analysis](../../docs/architecture/03-multimodal-analysis.svg), and [corpus-grounded consistency](../../agents/brand-consistency-audit/). Keep the current text-contract path separate from proposed source receipts, media availability, and reference-corpus versions. **Board references:** [Nina’s strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System) · [Nina’s wireframes (Figma)](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design); an assignment-specific submission board is not verified.

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Part 1 Complete (8): real job posting with link, company and title, 3 requirements, reason | Partly | Real posting, link and three quoted requirements are done. The one-sentence personal reason needs a person. The page shows no posting date, so check the link again. |
| Part 1 Excellence (+2): hiring manager, team structure, recent initiatives | NOT DONE: needs a person | The posting names no hiring manager. None is guessed. Needs a signed-in LinkedIn search. |
| Part 2 Complete (16): table with 3+ gaps, clear Madison solutions, job-specific | Partly | Five rows tied to the posting, each with a Madison answer. The "I Have" column needs a person. |
| Part 2 Excellence (+4): tech stack research, industry context | Partly | Only what the posting names (n8n, GA4) is cited. Context comes from four open postings. No deeper stack research could be verified. |
| Part 3 Problem Statement (8) | Done | Specific problem, four user groups, three costs. No size figure, on purpose. |
| Part 3 Proposed Solution (8) | Done | Three agents, why Madison (grounded in the repository), what is technically interesting |
| Part 3 User Stories (8) | Done | Three stories in the brief's format, each mapped to an agent and a field |
| Part 3 Success Metrics (8) | Partly | Six metrics with a measurement method each. All are targets to be measured. The targets are proposals until Nina and Nik Bear Brown confirm them. |
| Part 3 Excellence (+8): industry research | NOT DONE: needs a person | No statistic with a checkable source was found. A sourced figure is still needed. |
| Part 3 Excellence (+8): tools and API references, edge cases, professional format | Done | Named n8n nodes and the model runner. Thirteen edge cases and failure modes. |
| Part 4 Agent Design (12): 3+ agents, distinct roles, clear flow | Done | Three agents, a sequence diagram, one block added per agent |
| Part 4 MVP Scope (12): one workflow, 3 to 5 nodes, realistic scope | Partly | One workflow, five node types, a long not-built list. Nine nodes on the canvas, which is over the brief's 3 to 5, and the reason is stated. |
| Part 4 Excellence (+3): specific n8n nodes researched | Done | Five node types checked against the n8n documentation on 30 November 2026 |
| Part 4 Excellence (+3): data schema between agents | Done | Contract v1.0 with field rules, an example file and a checker that passes on it |
| Madison integration (deduction if missing) | Done | The project is a three-agent Madison component |
| Scope is realistic (deduction if not) | Done | One workflow, no interface, no storage |
| Submission: public Figma link with comments on | NOT DONE: needs a person | This README is laid out in board sections. Building and sharing the board needs a Figma account. |
| Submission: screen grab of the full board, PNG or PDF, 5 to 25 MB | NOT DONE: needs a person | Needs the board to exist first |
| The workflow itself | Not part of this assignment | It is built and run in Assignment 3. Nothing here claims it has run. |

### Sources read for this assignment

- Bookipi Group posting: https://bookipi.com/jobs/ai-automation-specialist/ (read 30 November 2026)
- Vovi posting: https://apply.workable.com/vovi/jobs/view/77BE1C952C.md (read 30 November 2026)
- Madison README, file list and `n8n-workflows/Readme.md`: https://github.com/Humanitariansai/Madison (read with `gh` on 30 November 2026)
- n8n documentation, read 30 November 2026:
  - Webhook: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/
  - Code: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.code/
  - If: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.if/
  - Execute Command: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executecommand/
  - Respond to Webhook: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.respondtowebhook/
  - Basic LLM Chain: https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.chainllm/
  - Structured Output Parser: https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.outputparserstructured/
- Jung AI project documents in `../../docs/`
