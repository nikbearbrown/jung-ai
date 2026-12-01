# Assignment 4: "Scale Your Thing & Add Intelligence"

**Worked with Jung AI as the project. 100 points maximum. Board sections follow the brief in order.**

## Summary

- The n8n workflow `jung-ai-copy-test` now runs three agents (Pattern Extractor, Archetype Scorer, Voice Coach) on the real brand copy from Assignment 3 and returns the hand-off object from Assignment 2, contract v1.0. It ran 61 requests on 30 November 2026. All 61 finished and all 61 passed the contract check.
- Each result becomes a report a person can read: the label, the top two, a wheel drawn from the real scores, the whole blend, the phrases and the coach's flags. Twelve reports are in `outputs/reports/`.
- Speed held: 1 request in 21.29 s, 10 in 60.58 s, 50 in 169.98 s, four at a time, no failures. The ceiling was not found.
- Quality did not hold as well. Run three times, the same text kept its top archetype in 8 of 12 cases and its label in 5 of 12. The top archetype matched Nina's reference label for 15 of 37 brands. That is agreement with one strategist's labels, not accuracy.
- The demo video and the Figma board are **NOT DONE: needs a person**. The script is written.

Files in this folder:

| File | What it is |
|---|---|
| `README.md` | This document |
| `workflow/workflow_v2.json` | The n8n workflow export, `jung-ai-copy-test` (10 nodes, 5 node types). Importable. |
| `pipeline/jung.py` | The three agent steps, the fixed rules, the model call, the retry and the call log |
| `pipeline/prompts/` | The three agent prompts and the shared list of the 12 archetypes |
| `pipeline/check_handoff.py` | Extended copy of the Assignment 2 checker. Shares no code with `jung.py`. |
| `pipeline/select_inputs.py` | Picks the copy to score and lays out the test stages |
| `pipeline/run_batch.py` | Sends a stage of requests to the webhook and times each one |
| `pipeline/make_report.py` | Writes the reports and the wheel SVGs |
| `pipeline/analyze.py` | Counts everything quoted here into `runs/analysis.json` |
| `inputs/requests.jsonl`, `inputs/selection.json` | The 61 requests as sent, and how the brands were picked |
| `outputs/handoffs/` | 61 hand-off JSON files, one per request |
| `outputs/reports/`, `outputs/README.md` | 12 reports with 12 wheel SVGs, and the gallery index |
| `runs/` | Timing rows and summaries per stage, `analysis.json`, the contract check output, n8n server logs |
| `model-calls.jsonl` | One line per model call: agent, seconds, outcome |
| `scale_test_results.md` | The stress test, in the brief's format |
| `tests/` | Error-handling tests and their saved output |

**What ran where.** All 61 scored requests, and the smoke tests, went through the n8n webhook on `127.0.0.1:5699`. n8n's Execute Command nodes ran `pipeline/jung.py`, one step per agent. The same Python code can also run the whole chain without n8n (`python3 pipeline/jung.py run request.json`). That path was used for one first try and for the error tests. It produced none of the results reported here.

**Model.** `claude-haiku-5-5` for every call, through Claude Code headless (`claude -p`), no API key. 140 model calls in total across both assignments, against a budget of 160 (`runs/analysis.json`, `model_calls`): 3 for a first try, 3 for a smoke test, 134 for the three stages.

---

## Core Requirements (80 Points): "Make It Smarter"

## Part 1: Add Real Intelligence (20 points)

### What was added

Assignment 3 collected copy and judged nothing. Assignment 4 adds three agents that read it.

| Agent | What it decides or produces | Model call? |
|---|---|---|
| **1. Pattern Extractor** | Finds 3 to 8 phrases that signal an archetype. Quotes each word for word, tags it with one of the 12, names the marker, rates strength 1 to 3. | Yes |
| **2. Archetype Scorer** | Gives twelve independent scores, 0 to 100. A fixed rule in code, not the model, then picks the top two, sets confidence and applies the Single, Mixed or Confused label. | Yes, for the scores only |
| **3. Voice Coach** | Compares the result with the intended archetype. Flags the evidence phrases that pull away and says why. It does not rewrite. | Yes, when an intended archetype is given |

The name is always "Rebel" in the data. Mark and Pearson call this archetype the Outlaw.

**Where the intelligence is checked by plain code.** The model is never trusted on its own:

- Every quoted phrase must be found in the copy word for word, or it is dropped.
- The label, the top two, the confidence and the match come from written rules, so the same scores always give the same label.
- The Voice Coach can only point to an evidence id. The code fills in the phrase and the archetype it pulls toward, and refuses a flag that pulls toward the intended archetype.
- The label rule is computed twice, in Python and again in an n8n Code node. If they disagree the run fails.
- The Extractor and the Scorer never see the intended archetype. Only the Coach does.

### The workflow

`workflow/workflow_v2.json`: 10 nodes, the 5 node types planned in Assignment 2.

```mermaid
flowchart TD
  W["Webhook<br/>POST /webhook/jung-ai-copy-test"] --> C1["Code 1: check input,<br/>build hand-off, base64"]
  C1 --> IF{"If: enough copy<br/>and valid input?"}
  IF -- no --> R1["Respond: stopped early<br/>too_short or input error"]
  IF -- yes --> E1["Execute Command<br/>Agent 1: Pattern Extractor"]
  E1 --> E2["Execute Command<br/>Agent 2: Archetype Scorer"]
  E2 --> C2["Code 2: read steps,<br/>re-check label rule"]
  C2 --> E3["Execute Command<br/>Agent 3: Voice Coach"]
  E3 --> C3["Code 3: assemble result"]
  C3 --> R2["Respond: full hand-off"]
```

### What the AI produced on real data

One real run, `outputs/handoffs/s10-the-economist.json` (report: `outputs/reports/s10-the-economist.md`):

- **Input:** a 105-word excerpt of the brand's App Store text, brand name masked.
- **Extractor:** 5 phrases quoted from the copy, each tagged.
- **Scorer:** Sage 88, Jester 22. Rule output: label Single, "Sage leads at 88, 66 points ahead of Jester."
- **Coach:** intended Sage, match `match`, no line flagged.

A run that went the other way, `outputs/handoffs/s10-harley-davidson.json`: the home page that day led with a sale. Scores: Creator 52, Explorer 50, Everyman 45. Label Confused. Intended Rebel: `mismatch`, 5 lines flagged. The coach's summary: "it contains no clear challenge to the status quo that would signal a Rebel voice."

### Improvement over Assignment 3

| | Assignment 3 | Assignment 4 |
|---|---|---|
| What the workflow does | Collects and cleans copy | Reads copy and judges it |
| Model calls | 0 | 2 or 3 per request |
| Output | A CSV of text | A report per text, with scores, evidence and flags |
| Trigger | Manual | Webhook: any tool can POST copy and get a result |
| Checks | Is the record complete? | Is the reply valid? Are the phrases real? Do the rules hold? |

## Error Handling

**What could go wrong:**
- The copy is missing, too short (under 20 words) or too long (over 5,000 characters), or a field has a value that is not allowed
- The model returns text that is not the JSON asked for
- The model quotes a phrase that is not in the copy
- A model call hangs, or the `claude` process fails (network, rate limit, sign-in)
- An agent step crashes and prints nothing

**How we handle it:**
- Input problems are caught in Code 1 before any model call. The sender gets `status: "too_short"` or `status: "error"` with one plain sentence.
- A malformed reply gets one retry, with a note telling the model what was wrong. If the second reply is also unusable, the run returns `status: "error"` naming the agent.
- A phrase that is not in the copy is dropped. If every phrase was invented, the run returns `status: "error"`.
- A model call is stopped after 120 seconds. A timed-out or failed call gets one retry after a 3-second pause, then `status: "error"`. The pause is fixed, not exponential.
- Every Execute Command node is set to continue on error. If a step prints nothing usable, Code 2 or Code 3 builds a clear error hand-off, so the webhook always answers.
- A hard budget stops model calls past the limit, so a loop cannot run away.
- Every call is logged with its seconds and outcome in `model-calls.jsonl`.

**What was tested, and how.** In 140 real calls nothing failed: no malformed reply, no retry, no timeout (`runs/analysis.json`). So the failure paths were tested on purpose, with a stand-in for the model (`tests/fake_model.py`) that spends no model calls.

| Test | Through | Result | Saved in |
|---|---|---|---|
| 12 cases: too short, empty, missing, too long, wrong copy type, "Outlaw" as the intended name, malformed once, malformed always, invented phrases, timeout, crashed process, no intended archetype | Python chain, stand-in model | 12 of 12 behaved as expected and passed the contract check | `tests/error-tests-output.txt` |
| Too-short copy (3 words) | n8n webhook, real workflow | `too_short`, no model call | `tests/n8n-smoke/smoke-too-short.json` |
| Malformed reply every time | n8n webhook, stand-in model | `error`: "Pattern Extractor failed: malformed reply" | `tests/n8n-smoke/n8n-errtest-malformed.json` |
| Malformed once, then good | n8n webhook, stand-in model | `ok` after one retry per agent | `tests/n8n-smoke/n8n-errtest-retry.json` |
| Agent step cannot start (wrong folder) | n8n webhook | `error`: "Pattern Extractor or Archetype Scorer step failed: the step returned nothing usable." | `tests/n8n-smoke/n8n-errtest-stepcrash.json` |

Not tested: a real rate-limit error and a real network failure. Neither happened, and neither was forced.

### Where this differs from the Assignment 2 plan

| Assignment 2 said | What was built | Why |
|---|---|---|
| Execute Command runs `claude -p` directly | It runs `python3 pipeline/jung.py step <agent>`, which calls `claude -p` | The retry, the timeout and the call log need code around the call |
| The rank, confidence and label rule live in a Code node | They live in the Python step, and Code 2 re-computes the label as a cross-check | One copy of the rules serves both n8n and the Python path. The checker is a third, independent copy. |
| "One retry is a later addition" | One retry is built | This brief asks for error handling |
| The Coach always runs | The Coach makes no model call when no intended archetype is given | Assignment 2 already says nothing is flagged in that case. It saves a call. |
| Any run with no evidence left is an error | An error only if the model quoted phrases and all were invented. If the model finds no signal and returns none, the run continues. | Copy with no archetype signal should score low, not fail |
| Nine nodes | Ten nodes, same five types | The plan's own diagram had two Respond nodes and counted one |
| Not in the plan | The brand's name is replaced with `[brand]` before scoring | So the model reads the wording and cannot simply recognise the name. Product names are not masked. |

One more thing to be plain about: after the 61 requests ran, I corrected the wording of two error messages in Code 2 and Code 3 of the workflow file. The path a successful request takes was not changed.

---

## Part 2: Complete the Loop - Show Your Output (25 points)

**The test: "Could a non-technical person use this?"** The output is a one-page report per piece of copy, in plain words, with a picture. No n8n and no JSON needed to read it. Start at [`outputs/README.md`](outputs/README.md).

### A. Demonstrate End-to-End Flow (15 points)

## Complete Workflow Run

**Input Data:**
- 37 brands' copy from `../03-data-pipeline/data/brand_copy.jsonl`: one excerpt per brand, 24 from home pages and 13 from App Store listings (`inputs/selection.json`)
- Sent as 61 requests: 37 first runs, plus 24 repeats (12 texts run two more times) (`inputs/requests.jsonl`)
- Each request: the copy, `whose_brand: organization`, `copy_type: website` (the nearest allowed type for App Store text too), and for 12 of them the intended archetype, taken from Nina's board

**AI Processing:**
- Pattern Extractor quoted 307 phrases across the 61 runs, 3 to 7 per run. 2 more were dropped because they were not in the copy word for word.
- Archetype Scorer gave twelve scores per run. The fixed rule set the top two, the confidence and the label.
- Voice Coach compared 12 runs with the intended archetype: 4 `match`, 3 `partial`, 5 `mismatch`, and flagged 34 lines with a reason each.

**Final Output:**
- 12 reports as formatted markdown files, `outputs/reports/<run_id>.md`
- 12 archetype wheels as SVG images, drawn from the real scores, `outputs/reports/<run_id>-wheel.svg`
- 1 gallery page, `outputs/README.md`
- 61 hand-off files for anyone who wants the data, `outputs/handoffs/`

**Proof Output Exists:**
- The files are in this folder. Each report names its run and links to its hand-off file.
- `runs/contract-check-output.txt`: `PASS (61 file(s) checked)`
- Timing rows for every request: `runs/s1.jsonl`, `runs/s10.jsonl`, `runs/s50.jsonl`
- Screenshots: NOT DONE: needs a person.

**What a report holds** (see `outputs/reports/s10-chanel.md`):

1. The label and what it means, in one line
2. The top two archetypes with score and confidence
3. The wheel: all 12 scores as one shape, with the intended archetype ringed
4. The copy that was tested, its source URL and the date it was read
5. The whole blend: all 12 scores in order
6. The phrases behind the result, each with the archetype it signals
7. The Voice Coach: match, summary and the flagged lines with reasons
8. How to read it: evidence, not a verdict

The wheel reuses the drawing from `../../visualizations/make_svgs.py` (12 spokes, three rings, one filled shape). Those were drawn from made-up scores. These are drawn from real ones.

### B. Output Gallery (10 points)

Twelve examples, one per reference archetype. All are local files. All came from real runs through the n8n workflow. The table is copied from `outputs/README.md`.

| # | What was produced | Where it went | File | Label | Top two | Quality check |
|---|---|---|---|---|---|---|
| 1 | Copy test report: innocent drinks | Local file | [report](outputs/reports/s1-innocent-drinks.md) | Single | Caregiver 58, Hero 42 | Reference Innocent: mismatch. 5 lines flagged. The copy talks about helping people and the planet. |
| 2 | Copy test report: IKEA | Local file | [report](outputs/reports/s10-ikea.md) | Confused | Creator 58, Explorer 45 | Mismatch with Everyman. On repeat runs this text got all three labels. |
| 3 | Copy test report: Adidas | Local file | [report](outputs/reports/s10-adidas.md) | Single | Hero 78, Magician 26 | Match. Same top and label on all three runs. |
| 4 | Copy test report: Harley-Davidson | Local file | [report](outputs/reports/s10-harley-davidson.md) | Confused | Creator 52, Explorer 50 | Mismatch with Rebel. The page led with a sale that day. |
| 5 | Copy test report: Lonely Planet | Local file | [report](outputs/reports/s10-lonely-planet.md) | Single | Explorer 78, Sage 52 | Match. One repeat run came out Mixed. |
| 6 | Copy test report: The Economist | Local file | [report](outputs/reports/s10-the-economist.md) | Single | Sage 88, Jester 22 | Match. Nothing flagged. Stable on all three runs. |
| 7 | Copy test report: OpenAI | Local file | [report](outputs/reports/s10-openai.md) | Single | Creator 72, Sage 45 | Mismatch with Magician. One repeat run came out Confused. |
| 8 | Copy test report: Chanel | Local file | [report](outputs/reports/s10-chanel.md) | Single | Creator 72, Ruler 56 | Mismatch with Lover. In one flag the coach put the marker's name in quotation marks as if it were copy. A real flaw. |
| 9 | Copy test report: Ben & Jerry's | Local file | [report](outputs/reports/s10-ben-jerry-s.md) | Confused | Caregiver 62, Jester 58 | Partial. Four points apart, and both repeat runs came out Single. |
| 10 | Copy test report: TOMS | Local file | [report](outputs/reports/s10-toms.md) | Single | Caregiver 72, Everyman 25 | Match. Nothing flagged. Stable. |
| 11 | Copy test report: Pinterest | Local file | [report](outputs/reports/s10-pinterest.md) | Mixed | Creator 72, Magician 66 | Partial. The top archetype changed on repeat runs. |
| 12 | Copy test report: Four Seasons | Local file | [report](outputs/reports/s50-four-seasons.md) | Mixed | Caregiver 72, Ruler 60 | Partial. The top archetype changed on one repeat run. |

Each row also has a wheel image next to the report, `<run_id>-wheel.svg`. The quality notes come from the reports and from `runs/analysis.json`, `consistency.per_text`.

---

## Part 3: Prove It Can Scale (20 points)

The full write-up in the brief's format is [`scale_test_results.md`](scale_test_results.md). The short version:

## Scale Testing Results

- Single request: **21.29 seconds** (3 model calls)
- 10 requests: **60.58 seconds** total, 4 at a time (3 model calls each). Per request: 16.38 to 22.77 s, median 19.8 s.
- 50 requests: **169.98 seconds** total, 4 at a time (101 model calls). Per request: 8.29 to 20.27 s, median 13.14 s. Nothing broke.
- Maximum capacity: **not found.** 61 of 61 requests succeeded. The test stopped at the limits set for this exercise: 160 model calls in all, and 4 requests at a time.

Sources: `runs/s1.summary.json`, `runs/s10.summary.json`, `runs/s50.summary.json`.

## What Breaks First

- API rate limits hit at: not hit in 140 calls
- Memory issues at: not measured
- Timeout errors at: none. Slowest model call 12.43 s, timeout 120 s.
- Cost per 100 requests: about $0.19 by the figure the `claude` command prints. This is not a bill. See `scale_test_results.md`.
- **What broke first was repeatability, not speed.** See the consistency check below.

## Production Readiness

- Could this run 24/7? **No.** It runs on one laptop with a personal Claude Code login, its ceiling is unknown, nothing is queued, and its labels change between runs.
- Estimated monthly cost at 1000 requests/day: about $56 by the printed figure, with the same caution.
- Required monitoring: error share by agent, contract failures, seconds per call, retries and dropped phrases, repeat-run agreement on a fixed set, and calls against the budget.

### Quality check (a): agreement with Nina's reference labels

**This is not accuracy.** It describes how often the tool's top archetype for one short excerpt matched one strategist's label for the brand as a whole. The label is an interpretation, and `../../docs/existing-material.md` already lists brands where the book and the board disagree.

| | Brands | Share |
|---|---|---|
| Brands scored | 37 | |
| Top archetype is the reference label | 15 | 40.5% |
| Reference label is in the top two | 18 | 48.6% |

By reference archetype (`runs/analysis.json`, `agreement_with_reference_labels`):

| Reference | Brands | Top matched | What the tool put on top |
|---|---|---|---|
| Innocent | 3 | 0 | Caregiver, Caregiver, Magician |
| Everyman | 3 | 1 | Creator, Everyman, Ruler |
| Hero | 3 | 1 | Hero, Ruler, Explorer |
| Rebel | 3 | 0 | Creator, Magician, Lover |
| Explorer | 3 | 3 | Explorer, Explorer, Explorer |
| Sage | 3 | 3 | Sage, Sage, Sage |
| Magician | 3 | 0 | Creator, Creator, Creator |
| Lover | 3 | 1 | Creator, Explorer, Lover |
| Jester | 3 | 1 | Caregiver, Everyman, Jester |
| Caregiver | 4 | 1 | Caregiver, Magician, Explorer, Ruler |
| Creator | 3 | 3 | Creator, Creator, Creator |
| Ruler | 3 | 1 | Ruler, Lover, Caregiver |

What the numbers show, and what they do not:

- The tool put **Creator** on top for 9 of 37 brands and **Explorer** for 6. It never put Rebel or Innocent on top.
- By source of the copy: 9 of 24 home page excerpts matched, and 6 of 13 App Store excerpts. The two are too small to compare.
- Three brands per archetype is a small sample. One brand moves a row by a third.
- The data cannot say who is right when they differ. The excerpt may not carry the brand's archetype (a home page on a sale weekend, an app description listing features). The scoring prompt may lean toward Creator when copy says "create", "design" or "build". The model may also know these brands despite the masked name. Sorting these out needs strategists to label the same excerpts, which is the measure Assignment 2 planned.

### Quality check (b): consistency across repeat runs

Twelve texts, one per reference archetype, each run three times. Same input, same prompts, same model (`runs/analysis.json`, `consistency`).

| | Texts | Out of |
|---|---|---|
| Same top archetype on all 3 runs | 8 | 12 |
| Same label on all 3 runs | 5 | 12 |
| Same top archetype and same label on all 3 runs | 4 | 12 |

| Text | Top archetype, runs 1 / 2 / 3 | Label, runs 1 / 2 / 3 | Top score | Lead over second |
|---|---|---|---|---|
| innocent drinks | Caregiver / Caregiver / Caregiver | Single / Single / Single | 58, 72, 78 | 16, 37, 34 |
| IKEA | Creator / Creator / Creator | Confused / Single / Mixed | 58, 74, 56 | 13, 22, 10 |
| Adidas | Hero / Hero / Hero | Single / Single / Single | 78, 72, 72 | 52, 36, 50 |
| Harley-Davidson | Creator / Creator / Everyman | Confused / Confused / Confused | 52, 45, 45 | 2, 3, 0 |
| Lonely Planet | Explorer / Explorer / Explorer | Single / Mixed / Single | 78, 68, 78 | 26, 6, 18 |
| The Economist | Sage / Sage / Sage | Single / Single / Single | 88, 84, 82 | 66, 68, 64 |
| OpenAI | Creator / Creator / Creator | Single / Single / Confused | 72, 62, 45 | 27, 20, 5 |
| Chanel | Creator / Lover / Creator | Single / Mixed / Single | 72, 72, 65 | 16, 10, 20 |
| Ben & Jerry's | Caregiver / Caregiver / Caregiver | Confused / Single / Single | 62, 72, 72 | 4, 17, 17 |
| TOMS | Caregiver / Caregiver / Caregiver | Single / Single / Single | 72, 74, 68 | 47, 52, 32 |
| Pinterest | Creator / Magician / Magician | Mixed / Confused / Confused | 72, 66, 72 | 6, 10, 14 |
| Four Seasons | Caregiver / Caregiver / Ruler | Mixed / Mixed / Confused | 72, 68, 55 | 12, 6, 3 |

- For each text, the largest change in any one archetype's score across its three runs had a median of 22.5 points. The largest was 42.
- Results hold when one archetype leads by a wide margin (Adidas, The Economist, TOMS). They move when the top two are close.
- The Assignment 2 target was the same top archetype and label in 9 of 10 pieces across five runs. With three runs, 4 of 12 held both. The target is not met.

### The label thresholds: what the data says

The rule is unchanged from Assignment 2: 50 or more to lead, a 15-point lead to be Single, and for Mixed a second place 15 points clear of third. These were first guesses and they still are. **They were not changed.**

Label distribution they produced:

| | Single | Mixed | Confused |
|---|---|---|---|
| 37 brands, first run | 17 | 4 | 16 |
| All 61 requests | 31 | 8 | 22 |

Facts about the 37 first runs (`runs/analysis.json`, `threshold_facts_first_runs`):

- Top score: lowest 35, median 58, highest 88. 11 of 37 had a top score under 50, which makes them Confused whatever the gaps are.
- 5 more were Confused with a top score of 50 or more, because both gaps were under 15.
- Lead over second: median 16. For 13 of 37 the lead was between 10 and 19, within 5 points of the 15-point line.
- Confidence of the top archetype: 5 high, 21 medium, 11 low.

What this suggests, for Nina and Nik Bear Brown to decide:

1. **The 15-point line is thinner than the run-to-run movement.** A score can move 20 points between runs, and a third of the brands sit within 5 points of the line. That is enough to explain why 7 of 12 texts changed label. A label taken from one run is not stable with this rule.
2. **Averaging a few runs before applying the rule would likely steady the label.** That costs more model calls. It was not tested here.
3. **Confused covers two different things:** nothing reaches 50 (11 cases), and three archetypes are bunched together above 50 (5 cases). A reader may want to know which.
4. **Mixed is rare** (4 of 37) because it needs both a close top two and a clear third.
5. None of this says where the lines should be. That needs strategists' labels on the same excerpts.

---

## Part 4: Professional Package (15 points)

### Executive Summary (1 page in Figma) (6 points)

> **One board page. Place this block on the Figma board as is.**

# Jung AI: know who your brand sounds like

**Problem solved.** A brand picks a personality, and the copy it publishes drifts away from it one post at a time. Sentiment tools and style checkers do not say who the copy sounds like.

**Solution approach**
- One n8n workflow, three small agents, one JSON hand-off
- Pattern Extractor quotes the phrases that signal an archetype
- Archetype Scorer gives twelve scores. A written rule, not the model, sets the label: Single, Mixed or Confused.
- Voice Coach compares the result with the archetype you intend and flags the lines pulling away. It does not rewrite.
- Every result is a one-page report with a wheel, the whole blend and the evidence

**Sample result** (real run, `outputs/reports/s10-the-economist.md`): label Single, Sage 88, Jester 22, 5 phrases quoted, intended Sage, match, nothing flagged.

**Current performance, measured 30 November 2026**

| Measure | Result |
|---|---|
| Requests run | 61, all finished, all passed the contract check |
| Time for one request | 21.29 s |
| 50 requests, four at a time | 169.98 s, no failures |
| Quoted phrases found word for word in the copy | 307 kept, 2 dropped |
| Same top archetype on three runs | 8 of 12 texts |
| Same label on three runs | 5 of 12 texts |
| Top archetype matches one strategist's label for the brand | 15 of 37 brands (agreement, not accuracy) |

**Business value delivered.** A team can send any piece of copy to one address and get back a readable report in about 20 seconds, with the evidence shown. No time or money saving is claimed, because none was measured: nobody has yet timed a strategist doing the same reading by hand.

**What is not ready.** Labels change between runs. Agreement with a strategist is under half on short excerpts. The label thresholds are uncalibrated. A result is evidence, not a verdict.

`Built with n8n + Claude Code headless (claude-haiku-5-5)`

### Technical Architecture (1 diagram in Figma) (5 points)

Data flow, AI components, integration points and failure paths. Dashed lines are failure paths.

```mermaid
flowchart TD
  subgraph A3["Assignment 3 data"]
    D[("brand_copy.jsonl<br/>179 records")]
  end
  D --> SEL["select_inputs.py<br/>one excerpt per brand,<br/>brand name masked"]
  SEL --> RB["run_batch.py<br/>POST, up to 4 at a time"]
  RB -->|HTTP POST JSON| W

  subgraph N8N["n8n workflow jung-ai-copy-test, 127.0.0.1:5699"]
    W[Webhook] --> C1["Code 1<br/>check input, build hand-off"]
    C1 --> IF{"If<br/>enough copy,<br/>valid input?"}
    IF -- yes --> E1[["AI: Pattern Extractor<br/>Execute Command"]]
    E1 --> E2[["AI: Archetype Scorer<br/>Execute Command"]]
    E2 --> C2[Code 2<br/>re-check label rule]
    C2 --> E3[["AI: Voice Coach<br/>Execute Command"]]
    E3 --> C3[Code 3<br/>assemble result]
    C3 --> R2["Respond: hand-off v1.0"]
    IF -. "too short, too long,<br/>bad field" .-> R1["Respond:<br/>too_short or error"]
    E1 -. "step printed nothing" .-> C2
    E2 -. "step printed nothing" .-> C2
    C2 -. "status error passes<br/>straight through" .-> C3
    E3 -. "step printed nothing" .-> C3
  end

  subgraph PY["pipeline/jung.py, one step per Execute Command"]
    M["claude -p<br/>claude-haiku-5-5<br/>no API key"]
    V["Checks in code:<br/>phrase in copy, 12 scores,<br/>rank, confidence, label, match"]
    L[("model-calls.jsonl")]
    M --> V
    M -. "malformed reply, timeout,<br/>failed call, one retry,<br/>then status error" .-> V
    M --> L
  end
  E1 <--> M
  E2 <--> M
  E3 <--> M

  R2 --> H[("outputs/handoffs/*.json")]
  R1 --> H
  H --> CK["check_handoff.py<br/>independent contract check"]
  H --> REP[make_report.py]
  REP --> OUT[/"Report (.md) + wheel (.svg)<br/>for a person to read"/]
  H --> AN["analyze.py<br/>agreement, consistency, timings"]
```

| Integration point | What crosses it |
|---|---|
| Sender to n8n | HTTP POST to the webhook, JSON in, hand-off JSON out |
| n8n to the agent step | A shell command with the hand-off as base64 text. Raw copy never reaches the command line. |
| Agent step to the model | `claude -p`, prompt on standard input, system prompt from `pipeline/prompts/` |
| Hand-off to the report | Files on disk |

### Live Demo / PDF Screenshot Walkthrough (4 points)

**NOT DONE: needs a person.** A recording or a live demo needs someone to give it, and a PDF is not kept in this repository. The script is ready.

**Walkthrough script (4 minutes)**

| Time | Show | Say | Key point |
|---|---|---|---|
| 0:00 to 0:30 | The executive summary | "Jung AI reads a piece of brand copy and tells you which of the 12 archetypes it sounds like, and shows you why." | What it is for |
| 0:30 to 1:10 | The n8n canvas, 10 nodes | "One webhook in. Three agents, each its own node. Code nodes check the work between them." | Each step can be read and replaced |
| 1:10 to 2:00 | Terminal: POST one piece of copy with `curl`. Wait about 20 seconds. | "I send copy and the archetype we intend. About twenty seconds." | It runs live |
| 2:00 to 3:00 | `outputs/reports/s10-chanel.md` rendered | "Here is what a brand manager sees. The label. The wheel. The phrases, quoted from the copy. And the lines the coach flagged, with a reason." | Evidence, not a verdict |
| 3:00 to 3:30 | `scale_test_results.md` | "Fifty requests in under three minutes, none failed. We did not find the ceiling." | Honest limits |
| 3:30 to 4:00 | The consistency table | "Here is the weak spot. Run three times, the label held for 5 of 12 texts. That is the next thing to fix." | What is not ready |

**Backup plan if the demo fails**

1. If the webhook does not answer: check that n8n is running on port 5699 and the workflow is active. If it is not back within a minute, move on.
2. Show a saved run instead: `tests/n8n-smoke/smoke-n8n-full.json` is a real reply from the webhook, and `outputs/reports/` holds 12 finished reports.
3. If n8n will not start at all: run the same chain without it, `python3 pipeline/jung.py run tests/req-dev.json`. Say plainly that this is the Python path, not n8n.
4. If the model is unreachable: show the error path. The workflow answers with `status: "error"` and names the agent. That is a feature worth showing.

---

## Setup: how to run it

Needs n8n (1.113.3 used here), Python 3 (standard library only) and Claude Code signed in (`claude` on the path). No API key. From this folder:

```bash
export N8N_USER_FOLDER="$PWD/../03-data-pipeline/.n8n-local"   # a local n8n folder, not your own n8n data
export N8N_PORT=5699
export N8N_LISTEN_ADDRESS=127.0.0.1                            # this machine only
export JUNG_A4_DIR="$PWD"
n8n import:workflow --input=workflow/workflow_v2.json
n8n update:workflow --id=jungAiCopyTest0002 --active=true
n8n start
```

Wait for the line `Activated workflow "jung-ai-copy-test"`. A request sent before that line gets "Cannot POST". That happened here once. Then, in a second terminal:

```bash
curl -s -X POST http://127.0.0.1:5699/webhook/jung-ai-copy-test \
  -H 'Content-Type: application/json' -d @tests/req-dev.json
```

Execute Command is on by default in n8n 1.113.3, so nothing was changed to enable it. From n8n 2.0 it is off by default and has to be turned on for a local instance. Stop n8n with Ctrl+C when done.

---

## Excellence Points (20 Points): "Make Us Say 'Wow'"

These points are competitive, so they cannot be claimed here. What exists:

| The brief looks for | What is in this folder |
|---|---|
| Real AI intelligence, not just API calls | Three agents with separate jobs, and plain code that checks each one's work |
| Production architecture | A call log, a call budget, a retry, a timeout, and an independent contract check on every result. No cache and no queue. |
| Clear ROI | Not claimed. No time saving was measured. |
| Scalable solution | 50 requests at 4 at a time with no failure. The ceiling is unknown. |
| Honest documentation | The agreement and consistency numbers are reported as measured, including where they are weak |

The brief's list of past work includes a "JungAI that identifies brand archetypes AND writes in that voice." This build does not write in a voice. Rewriting copy is out of scope for v2 by a fixed decision of this project.

---

## Latest project evidence (December 2026)

![Actual locally tested text workflow and kept artifacts.](../../docs/architecture/05-tested-assignment-workflow.svg)

Keep two findings separate: **61/61** saved requests completed and passed the output contract, while repeated judgments were unstable. The [combined-stage analysis](runs/analysis.json) finds 8/12 unchanged top archetypes and 5/12 unchanged labels across three readings, with both stable in 4/12. [Assignment 10](../10-brand-storytelling/measured-results.txt) deliberately uses just the 50-request stage, which includes 12 pieces with multiple readings *within that stage* and uses a two-read or three-read check. Its 9/12 top and 7/12 label counts are therefore not directly comparable with the three-reading audit here. Neither is accuracy against independent human labels.

For the board, use the **tested text** diagram above for this assignment. The [multimodal design](../../docs/architecture/03-multimodal-analysis.svg) and [brand-consistency design](../../docs/architecture/04-brand-consistency.svg) are follow-on proposals, not results of the 61 runs. **Board references:** [Nina’s strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System) · [Nina’s wireframes (Figma)](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design). No assignment-specific presentation board, screenshots or demo recording were added.

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Part 1: Add Intelligence (20): AI does something notably smarter | Done | Three agents on real data. 61 runs, all valid. |
| Part 1: basic error handling | Done | Input checks, one retry, timeout, dropped phrases, error hand-offs. 12 of 12 test cases pass. Real rate-limit and network errors were not seen or forced. |
| Part 2A: Demonstrate End-to-End Flow (15) | Partly | Input, processing, output and files are documented from real runs. Screenshots need a person. |
| Part 2B: Output Gallery (10): 10 to 15 examples | Done | 12 reports with 12 wheels, from real runs |
| Part 3: Scale Testing (20): honest documentation of limits | Partly | 1, 10 and 50 requests run with real timings. The breaking point was not reached, memory was not measured, and the cost figure is not a bill. |
| Part 4: Executive Summary, 1 page in Figma (6) | Partly | The page is written above. Placing it in Figma needs a person. |
| Part 4: Technical Architecture, 1 diagram in Figma (5) | Partly | Mermaid diagram with AI components, integration points and failure paths. Placing it in Figma needs a person. |
| Part 4: Live Demo / PDF Screenshot Walkthrough (4) | NOT DONE: needs a person | Script, key points and backup plan are written |
| Excellence (20) | Partly | Competitive. See the table above. |
| Checklist: enhanced n8n workflow with smart AI features | Done | `workflow/workflow_v2.json` |
| Checklist: 10 to 15 examples of actual, usable outputs | Done | `outputs/reports/` |
| Checklist: scale testing results with real numbers | Done | `scale_test_results.md` |
| Checklist: executive summary (1 page Figma) | Partly | Written, not on a board |
| Checklist: technical architecture diagram (Figma) | Partly | Written, not on a board |
| Checklist: demo video / screenshot walkthrough | NOT DONE: needs a person | |
| Submit: Figma board (summary, diagram, scale screenshots, gallery, before/after) | NOT DONE: needs a person | Every section here is laid out to be placed on a board. The before/after table is in Part 1. |
| Submit: `workflow_v2.json` | Done | `workflow/workflow_v2.json` |
| Submit: `demo_walkthrough.pdf` or demo video | NOT DONE: needs a person | |
| Submit: `scale_test_results.md` | Done | |
| Submit: `outputs/` folder | Done | |
| Deduction: no intelligence improvement | Does not apply | See the before/after table |
| Deduction: only raw JSON outputs | Does not apply | Reports and wheels |
| Deduction: fake scale testing | Does not apply | Timing rows for all 61 requests are saved |
| Deduction: missing Figma materials | Applies until a person builds the board | |
| Deduction: no error handling | Does not apply | See Error Handling |
| Assignment 2 metric: 100% of evidence phrases word for word | Done | Enforced on every run. 2 phrases dropped. |
| Assignment 2 metric: 100% of finished runs pass the checker | Done | 61 of 61 |
| Assignment 2 metric: under 60 seconds per result | Done | Slowest request 22.77 s |
| Assignment 2 metric: agreement with three strategists, 70% | NOT DONE: needs a person | Only one strategist's brand-level labels exist. 15 of 37 matched. |
| Assignment 2 metric: consistency, 9 of 10 | Partly | Measured with three runs, not five. 4 of 12 held both top and label. Not met. |

### Sources

- Data: `../03-data-pipeline/data/brand_copy.jsonl`, collected 30 November 2026
- Reference labels: `../../docs/archetype-system.md` (Nina's board)
- The contract, the rules and the planned workflow: `../02-project-plan/README.md`
- The wheel drawing: `../../visualizations/make_svgs.py`
