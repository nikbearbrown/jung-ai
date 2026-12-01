# Assignment 6A: Wrap Your Tool

**Worked with Jung AI as the project. 100 points maximum. Board sections follow the brief in order.**

## Summary

- A working interface is built and was run: one web page and a small Python server in `app/`, around the Assignment 4 pipeline. It follows Nina's Paste, Analyzing and Result screens and the Assignment 8 palette and typefaces.
- It reads each piece of copy **three times** and shows the spread, because Assignment 4 measured that one reading is not stable. Six requests went through its HTTP endpoint on 30 November 2026: three full results and three plain-English refusals. All are saved in `runs/`.
- The screenshots in `screenshots/` are real, taken from the running app with headless Chrome.
- **A public URL is NOT DONE: needs a person.** The app answers on this computer only. **User testing with three people is NOT DONE: needs a person.** No session was run and none is invented. The full test kit is in `test-kit/`.
- So no change "based on feedback" is claimed, and the one-thing statement is not revised. The positioning matrix is drawn, with uncertain placements marked.

Files in this folder:

| File | What it is |
|---|---|
| `README.md` | This document |
| `app/index.html` | The page: Paste, Analyzing, Result. Styles and script are inside it. Nothing is loaded from another site. |
| `app/server.py` | The server. Python standard library only. Binds to `127.0.0.1`. |
| `app/engine.py` | The three-readings step. Imports the Assignment 4 code. Holds no prompt and no scoring rule of its own. |
| `runs/req-*.json`, `runs/resp-*.json` | Six requests as sent and the six replies |
| `runs/model-calls.jsonl` | One line per model call: run, agent, seconds, outcome. 20 calls. |
| `runs/server-log.jsonl` | One line per request: time, status, seconds. No pasted text. |
| `screenshots/*.png` | Five screenshots from the running app |
| `screenshots/capture.py` | Takes them. Python standard library only. |
| `positioning-matrix.svg` | The 2x2 diagram |
| `test-kit/` | Recruiting criteria, consent wording, session script, tasks, observation sheet, empty results table |

**How to run it.** Needs Python 3 and Claude Code signed in (`claude` on the path). No install step and no API key.

```bash
cd assignments/06a-wrap-your-tool
python3 app/server.py          # then open http://127.0.0.1:5707/
```

Stop it with Ctrl+C. A full analysis makes six model calls, or seven when an intended archetype is given.

---

## Core Requirements (80 Points) - "Make It Real"

## Part 1: The Interface (30 points)

### Where this differs from the brief

| The brief asks | What was built | Why |
|---|---|---|
| A Gradio or Streamlit interface | One HTML page and a Python standard-library server | No dependency to install. The wireframes and the Assignment 8 style guide could be followed exactly. It is still a working front end a person can sit down with. |
| Deployed at a public URL | Runs on this computer only | See "Tool URL" below. NOT DONE: needs a person. |

### The brief's minimum requirements

| Requirement | Met? | Evidence |
|---|---|---|
| Accepts the inputs the tool needs (Data Contract) | Yes | Copy, "Whose brand?", kind of copy, optional intended archetype, optional name |
| Produces the outputs defined in the brief's Part 4 | Yes | Label, top two, all 12 scores, quoted phrases, Voice Coach flags, and how steady the reading was |
| Shows something useful, not a JSON blob | Yes | `screenshots/02-completed-run.png` |
| Handles bad input in plain English | Yes | `runs/resp-01-too-short.json`, `resp-04-too-long.json`, `resp-05-wrong-copy-type.json`, `screenshots/03-error-state.png` |
| Deployed and reachable at a public URL | **No** | NOT DONE: needs a person |

### A. Interface Walkthrough (15 points)

**Tool URL:** `http://127.0.0.1:5707/` on the computer that runs it. **There is no public URL. NOT DONE: needs a person.** Deployment is the owner's decision, and nothing was deployed or exposed. What hosting would need:

1. **A different way to reach the model.** The pipeline calls the `claude` command on this laptop, with a personal Claude Code login. A hosted app cannot use that. It needs its own service credentials and a known rate limit. That is a decision for Nik Bear Brown, since the project's rule for these runs is Claude Code headless and no API key.
2. **A privacy decision.** The wireframes leave "is pasted text saved?" open. This build saves nothing, but the text still goes to a model provider. A public page needs that written down.
3. **Limits.** Sign-in or a rate limit, and a queue. Today one analysis runs at a time and a second visitor is asked to wait.
4. **A host that runs Python**, with HTTPS. The page itself is one static file.

**Input fields** (in the order of Nina's Paste screen, `../../docs/wireframes.md`):

- **Whose brand?** Me or My organization. It sets the wording of the result and which kinds of copy are offered. The fixed decisions say every test starts here.
- **What are you testing?** Copy. Images, Visual identity, and Video and sound are shown and marked Planned, as in the wireframe.
- **Name** (optional). The person's or company's name. If it appears in the copy it is swapped for `[brand]` or `[name]` before reading, so the result comes from the wording and not the reputation. Assignment 4 did the same.
- **What kind of copy is it?** LinkedIn About, website, ad and so on. It is recorded with the result. It does not change the scoring.
- **Paste your copy.** 20 words at least, 5,000 characters at most, with a live count. This is what gets read.
- **Which archetype do you intend?** (optional). One of the 12. If given, the Voice Coach compares the copy with it.

**Output display.** One page, top to bottom: a headline with the label in words ("Single. Your copy reads as Sage."); two cards for the top two archetypes with score, confidence and the range across readings; a box "How steady is this reading?" with one row per reading; the wheel of all 12 scores next to a table of the same numbers; the pasted copy with the evidence phrases underlined and tagged; the phrase table; then "Compared with what you intended". It is a page of sentences and one picture because the Part 2 user has to say something to a writer. They need phrases and plain words, not data.

**One design decision.** The steadiness box sits directly under the top two, above the wheel. A reader should learn how far to trust the label before they study the detail. In Assignment 4 the label held on three runs for 5 of 12 texts (`../04-scale-and-intelligence/runs/analysis.json`), so a result page that hid this would mislead.

**Error handling.** Input is checked before any model call, and the form keeps what was typed. Example, from `runs/resp-01-too-short.json`:

> "This is too short to read with confidence. You pasted 4 words and Jung AI needs at least 20. Paste a longer piece and try again."

Other messages cover no copy, copy over the limit, a missing choice, the model not answering, and a second request while one is running. No stack trace reaches the page.

### What the three readings add (and what they do not)

`app/engine.py` calls the Assignment 4 code and nothing else for the model work: `jung.new_handoff`, `jung.run_step` for the Extractor, Scorer and Coach, and `jung.label_for`, `jung.rank`, `jung.confidence_for`. The prompts stay in `../04-scale-and-intelligence/pipeline/prompts/`. There is no second copy.

What the engine adds:

1. The Extractor and Scorer run three times, at once.
2. Each archetype's score is the **middle** of its three scores. The fixed label rule is applied to those twelve numbers.
3. A phrase counts as evidence when at least two readings quoted it. Phrases quoted once are listed apart.
4. The lowest and highest score for each archetype, and each reading's own top archetype and label, are shown.
5. Every combined result is checked with the independent contract checker from Assignment 4.

**Not measured:** whether the middle of three readings is itself stable. The app says so on the result page. It shows the movement. It does not remove it.

### What ran

All six went to `POST /api/analyze` on 30 November 2026. Requests 1 to 5 were sent with `curl`. Request 6 was sent by the page itself, in headless Chrome.

| # | Request file | What was sent | Reply | Model calls | Seconds |
|---|---|---|---|---|---|
| 1 | `req-01-too-short.json` | 4 words | Refused: too short. HTTP 422. | 0 | 0.00 |
| 2 | `req-02-real-brand-no-intent.json` | A real home page excerpt from the Assignment 3 data (record `brewdog--home_page--1`), no intended archetype, name masked | **Confused.** Rebel 45, Jester 32. **Not steady:** the readings said Rebel / Confused, Rebel / Single, Jester / Confused. | 6 | 13.49 |
| 3 | `req-03-personal-illustrative-with-intent.json` | "Me", LinkedIn About, intended Sage. **The text is an illustrative sample written for this test. It is not a real person's profile.** | **Single.** Sage 88, Caregiver 45. Steady on top and label. Caregiver still moved 24 points. Match with Sage. 2 lines flagged. | 7 | 16.73 |
| 4 | `req-04-too-long.json` | 5,279 characters | Refused: over the limit. HTTP 422. | 0 | 0.00 |
| 5 | `req-05-wrong-copy-type.json` | "Me" with an organization's kind of copy | Refused: asks the user to choose the kind of copy. HTTP 422. | 0 | 0.00 |
| 6 | `req-06-browser-sample.json` | The "Try a sample" button: Jung AI's own words from `../../docs/creative-brief.md`, intended Sage | **Single.** Sage 78, Rebel 58. Steady on top and label. Ruler moved 31 points. Match with Sage. 3 lines flagged as pulling toward Rebel. | 7 | 24.41 |

- 20 model calls, all finished, none retried (`runs/model-calls.jsonl`). Model `claude-haiku-5-5` through `claude -p`, as in Assignment 4.
- All three full results passed the contract check (`contract_check` in each reply).
- Request 2 is a small thing worth noting. In Assignment 4 the tool never put Rebel on top. Here Rebel led a Rebel-labeled brand's excerpt on two of three readings, at 45 to 50. One text proves nothing either way.
- Request 6 is the brand reading itself. Assignment 7 says Jung AI's own copy should read as Sage first and Caregiver second. It read as Sage first and **Rebel** second, and the coach pointed at the lines that criticize other tools. That is one result on 76 words.
- Also tried and refused: a body that was not JSON (HTTP 400, plain message), and a request with another site's `Host` header (HTTP 403).

### B. Screenshots (15 points)

All five are real. `screenshots/capture.py` opened the running app in headless Chrome and drove the page: typed, clicked and waited. Both project typefaces were installed on this machine, so they show.

**Screenshot 1: Empty State** — `screenshots/01-empty-state.png`

![Empty state](screenshots/01-empty-state.png)

- **What it shows:** The Paste screen before any input. The question, the six fields in order, and the side panel "What to paste".
- **Why this matters:** The page has to explain itself. The heading asks the question, the first paragraph says what comes back and why it reads three times, and the side panel says what to paste. Whether that is enough for a first-time user is not known. Nobody has tested it.

**Screenshot 2: Completed Run** — `screenshots/02-completed-run.png`

![Completed run](screenshots/02-completed-run.png)

- **What it shows:** The real result of request 6: label Single, Sage 78 and Rebel 58, three readings that agreed on top and label, the wheel, the 12 scores, six quoted phrases and the Voice Coach's three flags.
- **Where the output went:** To the page only. The app saves nothing. For this record the test script copied the reply the page received to `runs/resp-06-browser-sample.json`.
- **One thing to be plain about:** this image was retaken once. After the first capture a caption under the wheel was cut off, so the caption was fixed and the **saved reply of the same run** was drawn again in the real page (`capture.py --rerender`). No second model run was made. Every number in the image is from run `ui-1796097028957`.

**Screenshot 3: Error State** — `screenshots/03-error-state.png`

![Error state](screenshots/03-error-state.png)

- **What it shows:** Four words pasted, Analyze pressed. The form is still filled in and a message sits at the top.
- **Error message shown:** "Not enough copy yet. This is too short to read with confidence. You pasted 4 words and Jung AI needs at least 20. Paste a longer piece and try again." It is plain English, it says what is wrong and what to do.

Two more, not asked for: `02a-analyzing.png` (the wait screen during request 6) and `04-result-phone-width.png` (the same result at 390 pixels wide).

### Checked, and not checked

| Checked | How |
|---|---|
| The page loads and all three screens work | Driven in headless Chrome, `screenshots/capture.py` |
| No sideways scroll at phone width | The page measured 390 pixels wide at a 390 pixel screen |
| Colors | Only the Assignment 8 pairs that pass AA are used for text |
| Meaning never rests on color alone | "1st" / "2nd", solid / dashed lines, A / B tags with different underlines |
| Pasted text is not written to disk | `runs/server-log.jsonl` and `runs/model-calls.jsonl` hold no copy |

**Not checked:** a screen reader, keyboard-only use by a person, other browsers, and what happens when the model is slow or down in real use. The Cancel link stops the page waiting. It cannot stop a reading that has already started.

**Differences from Nina's wireframes:**

- The sample is Jung AI's own brief, not "Maya's copy". No text for Maya's copy exists in the repository.
- "Take the quiz" is plain text that says the quiz is planned. The quiz is not built.
- One Result layout serves Single, Mixed and Confused. Nina has not designed a Confused screen. This one is a proposal.
- The steadiness box, the range brackets and the range bars on the wheel are additions. The Assignment 8 guide says showing confidence on the wheel "is not designed yet". This is a first try.
- "See a Mixed result" and "See a Single result" buttons are left out. They would need saved example results.

---

## Part 2: User Testing (25 points)

**NOT DONE: needs a person.**

No test session has been run. Nobody was recruited. There are no testers, no quotes and no findings, and none are written here. The brief warns that this is the part most often skipped or faked. It is skipped here, openly, because it needs real people.

What is ready instead, in `test-kit/`:

| The brief's step | Where it is |
|---|---|
| Three real users who match the Part 2 user, not classmates | Recruiting criteria and the mix to aim for: `test-kit/README.md`, section 1 |
| Say only: "This is a tool I built. I would like to watch you use it and hear your thinking." | The script uses those words: section 4 |
| Ask them to think aloud. Note where they pause, what they re-read, what they ask. | Five tasks, and `test-kit/observation-sheet.md` with a row per field and per part of the result |
| The four closing questions | Section 4, plus one about what they use today |
| Do not defend the interface | Rules for the builder, section 4 |
| Consent | Wording to read aloud: section 2 |
| Remote testing | Set-up: section 3. The app runs on one computer, so remote sessions need screen sharing with remote control. |

**Tester 1, Tester 2, Tester 3:** empty. The brief's blanks are laid out in `test-kit/results-table.md`.

**What you changed (or decided not to change, and why):**

- **Change 1:** none. **No change can be claimed until sessions happen.** There is no feedback to base one on.
- **Change 2:** none, for the same reason.

For the record, the choices below were made by the builder with no user input. They are the first things the sessions should test, and any of them may be wrong:

| Choice made without users | Risk |
|---|---|
| Reading three times and waiting 13 to 25 seconds | People may not wait, or may not care about the spread |
| The steadiness box above the detail | It may read as "this tool does not work" |
| Calling a result "Confused" in the headline | It may read as an insult, though it is said about the writing |
| Swapping the name for `[brand]` | People may think the tool changed their copy |
| No rewrite | People may expect one |

One change was made during the build, and not from feedback: the wheel caption fix described under Screenshot 2.

---

## Part 3: Competitive Positioning (25 points)

### Part A: Positioning Matrix (12 points)

![Positioning matrix](positioning-matrix.svg)

**Why these two axes.** The Part 2 user holds one draft and asks "does this still sound like us?". Two things decide whether a tool can answer. Does it read the draft itself? And is its answer about a personality, or about rules? The axes are different questions: a tool can read every draft and still only check rules.

**Axis 1 (horizontal):** what the answer is about. From **Rules and guidelines** to **A named archetype**.

**Axis 2 (vertical):** what the tool reads. From **What you tell it about the brand** to **The copy you wrote**.

Each placement is a judgment from the tool's own home page, read on 30 November 2026 (`../05-conductor-brief/checks/competitor-headings.json`). No tool was tried. "Not advertised" is not "tested".

- **Competitor 1: Markup AI.** Top left. It reads the copy: the page says every word is checked before it goes live. Its answer is about guidelines and quality. The word "archetype" is not in the page as served. This placement rests on clear statements.
- **Competitor 2: Jasper.** Left, mid height. **Uncertain.** It is presented as the writer: agents that produce marketing content in a brand voice the team sets. Whether it reads a finished draft and reports back is not shown on the page. The word "archetype" is not in the page as served.
- **Competitor 3: Branding5.** Bottom right, with an arrow upward. **Uncertain.** The page mentions archetypes, and its process starts with "share your brand details", so the archetype appears to come from what you tell it. But it also offers a "brand alignment" analysis of whether marketing is on-brand. If that reads real copy against a chosen archetype, Branding5 belongs higher. The arrow shows how far.
- **Your tool: Jung AI.** Top right. It reads the pasted draft, scores all 12 archetypes and names the top two. This is placed from what was built and run. It is a local test build, and its labels are not yet stable.

**The white space.** Top right: read the draft itself, and answer with a named personality and the evidence for it. Why it may be open: tools that read every draft grew out of style and compliance checking, where the answer is pass or fail against a rule. Tools that name archetypes grew out of strategy work, where the archetype is chosen once. Naming a personality from a draft is interpretive, and the answer moves between runs, which is awkward for a product that sells certainty. **This space may be less empty than it looks.** Branding5's alignment analysis may sit in it, and a larger tool could add an archetype layer. The matrix shows what the sites claim, not what the tools can do.

### Part B: Refined One-Thing Statement (13 points)

**Original one-thing (from Conductor Brief Part 6B):**

> Jung AI is the only archetype check that shows a brand manager the quoted phrases behind all 12 scores, and how far those scores moved across three readings, without asking them to trust a single unexplained label.

**What the user test revealed:**
Nothing. **NOT DONE: needs a person.** No user test was run, so testers have neither confirmed nor contradicted the claim.

**Revised one-thing statement:**
Not revised. The brief says a revised statement identical to the original means nothing was learned. That is the true state here: nothing has been learned from users yet. Writing a "revised" claim now would mean inventing a finding.

**Why this revision matters:**
It will, once there are sessions. Each part of the claim has a question in the test kit that could change it:

| Part of the claim | What the sessions could show | What would change |
|---|---|---|
| "the quoted phrases behind all 12 scores" | Whether testers read the phrases and find them useful | If they skip them, evidence is not the differentiator for this user |
| "how far those scores moved across three readings" | Whether the steadiness box builds trust or loses it | If it puts people off, the claim should lead with phrases and say less about spread |
| "a brand manager" | Whether in-house managers, agency people or individuals value it most | The named user |
| "without asking them to trust a single unexplained label" | What they use today, and whether that is really a bare label | The barrier named |

What the **build** showed, which is not a user finding: the claim can be delivered. Seven real three-reading results exist (three here, four in `../06b-build-the-recipe/logs/handoffs/`). Four were steady and three were not. So the spread is not decoration. On close to half of these few texts it changed what a careful reader should conclude.

---

## Excellence Scale (20 points)

Comparative, so not claimed. The brief's top band asks for an interface that is usable, a test that was real, and positioning that is defensible. The interface runs. The test has not happened.

---

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Part 1A: Interface Walkthrough (15): public URL, design decisions documented | Partly | Interface built, run and documented. **Public URL: NOT DONE: needs a person.** |
| Part 1B: Three Screenshots (15) | Done | Empty, completed run and error state, all from the running app. The completed-run image was redrawn once from the saved reply of the same run. |
| Part 2: User Testing (25): three real sessions | NOT DONE: needs a person | Full test kit in `test-kit/`. No sessions, testers, quotes or findings exist. |
| Part 2: at least one change based on feedback | NOT DONE: needs a person | No change can be claimed until sessions happen |
| Part 3A: Positioning Matrix (12) | Done | Diagram drawn, axes justified, all four tools placed with reasons. Two placements are marked uncertain. No tool was tried. |
| Part 3B: Refined One-Thing (13) | Partly | Original included. Not revised, because there are no test findings to apply. |
| Excellence Scale (20) | Partly | Comparative |
| Checklist: working interface deployed at a public URL | NOT DONE: needs a person | Runs on `127.0.0.1` only |
| Checklist: interface walkthrough (300 to 400 words) | Done | Part 1A |
| Checklist: screenshots 1, 2 and 3 | Done | `screenshots/` |
| Checklist: three user test sessions documented | NOT DONE: needs a person | |
| Checklist: at least one design decision made based on testing | NOT DONE: needs a person | |
| Checklist: positioning matrix diagram | Done | `positioning-matrix.svg` |
| Checklist: revised one-thing with evidence from testing | NOT DONE: needs a person | |
| Requirement: Gradio or Streamlit | Partly | A standard-library web app was built in their place. See "Where this differs". |
| Deduction: interface URL missing at submission (-20) | Applies until a person deploys it | |
| Deduction: fewer than 3 user testers (-10) | Applies until a person runs the sessions | |
| Deduction: no positioning matrix diagram (-8) | Does not apply | |
| Submit one PDF, `LastName_FirstName_A6A_WrapYourTool.pdf` | NOT DONE: needs a person | Markdown only in this repository |
| Figma board | NOT DONE: needs a person | Each section is laid out to be placed on a board as is |

### Sources

- The pipeline: `../04-scale-and-intelligence/pipeline/` (imported, not copied)
- The measured numbers on the result page: `../04-scale-and-intelligence/runs/analysis.json`
- Screens: `../../docs/wireframes.md`. Palette, typefaces and chart rules: `../08-visual-identity-and-wireframes/README.md`
- Sample copy: `../../docs/creative-brief.md` (key thought, insight, value proposition and tone)
- Request 2 copy: `../03-data-pipeline/data/brand_copy.jsonl`, record `brewdog--home_page--1`
- Competitors: `../05-conductor-brief/checks/competitor-headings.json`
