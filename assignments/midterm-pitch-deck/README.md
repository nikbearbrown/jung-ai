# Midterm: Present Your Madison Framework, the pitch deck

**Worked with Jung AI as the project. 100 points maximum (80 core, 20 relative).**

## Summary

- A 10-slide deck is built as one file, [`slides.html`](slides.html), in the Assignment 8 identity (the applied one). It follows the brief's ten slides in order. All slide text is 40 px on a 1280 by 720 slide, which prints at 30 points.
- Every slide has speaker notes: the words to say, the time, and the file each number comes from. The script is 1108 words and is laid out to end at 7:40, inside the 8-minute cap.
- The pitch is honest about the state. Nina built the first version. This worked example built and ran a scorer with three AI assistants and a local screen. Measured results are mixed: 15 of 37 agreement with one strategist's labels, and the same label on three runs for 5 of 12 texts. The deck shows that and the response to it.
- No market size, price, revenue or cost-of-the-problem figure is invented. None exists in the project record and none was sourced from outside. Those slides show the method and a marked "figure not yet sourced".
- **The live pitch, the PDF export, the Canvas upload, the rehearsal with a timer and the jargon test on a non-technical listener are NOT DONE: needs a person.** No recording was made.

Files in this folder:

| File | What it is |
|---|---|
| `README.md` | This document |
| `slides.html` | The deck. One file: HTML, inline CSS, a few lines of script. Images are linked by relative path from the other assignment folders. |
| `assets/tool-result-top.png`, `assets/tool-steadiness.png` | Two crops of the real screenshot [`../06a-wrap-your-tool/screenshots/02-completed-run.png`](../06a-wrap-your-tool/screenshots/02-completed-run.png). Cropped so the text is large enough on a slide. Nothing in them was redrawn. |

**How to open it.** Open `slides.html` in a browser, from inside this repository, so the linked images load. Right and left arrows move. `N` shows the speaker notes. Add `#4` to the address to open on slide 4.

**How to export the PDF** (NOT DONE: needs a person):

1. Open `slides.html` in Chrome.
2. Replace `[Presenter name]` on slide 1 first (edit the file).
3. File, Print. Destination: Save as PDF. Margins: None. Tick "Background graphics". The page size comes from the file: one slide per page, 13.33 by 7.5 inches.
4. Save as `YourName_MadisonPitch.pdf` and check it has 10 pages.
5. Upload to Canvas.

A test export with headless Chrome gave 10 pages at 960 by 540 points. The test file was not kept; this folder holds no PDF.

---

## The brief's requirements, in order

| The brief asks | Where it is | State |
|---|---|---|
| PDF slide deck | `slides.html`, export steps above | Partly. Deck done. **PDF: NOT DONE: needs a person.** |
| Live in-class pitch on Teams, camera on, screen shared, clear audio | Script below | **NOT DONE: needs a person** |
| Maximum 10 slides | 10 slides | Done |
| 8 minutes maximum | Script laid out to 7:40 at about 150 words a minute | Partly. **Timing with a real voice: NOT DONE: needs a person.** |
| 30-point minimum font | Every text element on every slide is 40 px or larger on a 1280 px slide, which is 30 pt on a 13.33 inch page. Checked by script. | Done. Text inside the screenshots and diagrams is smaller; those are pictures of real artifacts. |
| Slide 1, Title: project name, your name, one line | Slide 1 | Partly. **Presenter name is a placeholder.** |
| Slide 2, Problem: quantify the pain | Slide 2 | Partly. The pain is described. **No dollar or time figure: not yet sourced.** Method given in the notes. |
| Slide 3, Solution: no jargon | Slide 3, with a real result screen | Done |
| Slide 4, The Magic: "We use AI to..." in one sentence | Slide 4, with a real wheel | Done |
| Slide 5, Business Model: pricing, revenue projections | Slide 5 | Partly. A proposed free and paid split and the estimating method. **Price and revenue: not yet sourced.** |
| Slide 6, Go-to-Market: first 10 customers, channels | Slide 6 | Partly. A three-step plan from things that exist. **None of it has started.** |
| Slide 7, Competition | Slide 7, the positioning matrix | Done, with the limit stated: placed from home pages, no tool tried |
| Slide 8, Development Plan: status, what is left, timeline | Slide 8 | Partly. Status and next steps. **No dates exist, so none are shown.** |
| Slide 9, Proof of Concept | Slide 9, a real screen and three measured numbers; a live local demo is optional | Done as a visual. **Running it live: NOT DONE: needs a person.** |
| Slide 10, The Ask | Slide 10 | Partly. Three specific asks. **Funding amount: not set.** |
| Translation guide: no technical terms | "automated system", "three AI assistants working together", "brand personality" are used. "Archetype" is explained once on slide 3. | Done in the script. **Tested on a non-technical listener: NOT DONE: needs a person.** |
| File name `YourName_MadisonPitch.pdf`, uploaded to Canvas | Export steps above | **NOT DONE: needs a person** |

### One thing in the brief that does not add up

The brief gives each slide a time: 15, 75, 75, 45, 50, 50, 45, 40, 75 and 30 seconds. Those add up to 500 seconds, which is 8:20. The brief also says 8 minutes is a hard cap. This script keeps every slide at or under its allowance and ends at 7:40, which leaves 20 seconds for the screen switch on slide 9.

### What the deck says about the measured results

| Claim on a slide or in the script | Number | File |
|---|---|---|
| Test runs finished | 61 of 61, all passed the contract check | `../04-scale-and-intelligence/runs/analysis.json`, `requests` |
| Speed | 50 requests in 169.98 s, four at a time | same file, `timing_by_stage.s50` |
| Agreement with one strategist's labels | Top archetype matched for 15 of 37 brands; her label in the top two for 18 of 37. Agreement, not accuracy. | same file, `agreement_with_reference_labels` |
| Repeatability | 12 texts read three times: same top archetype for 8, same label for 5. Median largest score movement 22.5 points. | same file, `consistency` |
| Lean toward one archetype | Creator on top for 9 of 37 brands | same file, `tool_top_archetype_counts` |
| A full three-reading check | 13.49, 16.73 and 24.41 seconds in the three full requests | `../06a-wrap-your-tool/README.md`, "What ran"; `../06a-wrap-your-tool/runs/server-log.jsonl` |
| Jung AI's own copy | Sage 78, Rebel 58, three lines flagged | `../06a-wrap-your-tool/runs/resp-06-browser-sample.json` |
| Reported model cost | 0.00187 US dollars for a 3-call request, as reported by the command-line tool. Not a bill. | `../04-scale-and-intelligence/runs/analysis.json`, `model_calls` |
| Real excerpts ready for labeling | 179 | `../03-data-pipeline/data/quality-report.json` |

The response to the repeatability problem is on slide 9 and in its script: every result shows three readings and the range, and a deterministic, corpus-grounded measurement is under consideration ([`../../docs/consistency-second-axis.md`](../../docs/consistency-second-axis.md)). That direction is not decided. Whether the middle of three readings is itself steady has not been measured.

### Figures not sourced

| Slide | Figure the brief asks for | State | How to get it |
|---|---|---|---|
| 2 | The pain in dollars or time | **Figure not yet sourced** | Ask each test user how many drafts they review a week, how long a review takes and how long a late rewrite takes. Report the range. |
| 5 | Price | **Not yet set** | Ask the ten design partners what a check is worth and what they pay for the tools they use now. |
| 5 | Revenue projection | **Figure not yet sourced** | Teams times seats times price, once the first two are known from the design partners. |
| 5, 6 | Market size | Not shown | Needs a published count of brand and content teams with a source that can be checked. None was looked up for this deck. |
| 10 | Funding amount | **Not yet set** | A decision for Nik Bear Brown and Nina. |

---

## Timed script

About 150 words a minute. The same words are in the speaker notes of each slide (press `N`). Square brackets are stage directions or placeholders.

### Slide 1. Title

**0:00 to 0:15 (15 s).** Brief allows 15 s. 33 words to say; 37 words on the slide.

> I'm [presenter name]. This is Jung AI. It reads a piece of brand copy and tells you which brand personality it sounds like, and shows you why. Know who your brand sounds like.

Sources for this slide: One sentence and key thought: `assignments/README.md`, fixed decisions. Logo: `assignments/08-visual-identity-and-wireframes/logos/`. The presenter name is a placeholder: NOT DONE: needs a person.

### Slide 2. The Problem / Opportunity

**0:15 to 1:20 (65 s).** Brief allows 75 s. 162 words to say; 46 words on the slide.

> A brand team spends months deciding who the brand is. A wise guide. A hero. A rebel. Then the brand starts publishing, and that personality goes out one post at a time. More of those posts are now drafted by AI. How do teams check today? Three ways. A senior person reads the draft and says, that doesn't sound like us. Good judgment, but that person can't read everything, and often can't say why. Or someone asks a chatbot. It gives one label, no evidence, and maybe a different label on the next try. Or they use a style tool, which checks terms and grammar. A rule is not a personality. A post can be positive, correct and on style, and still sound like somebody else. I can't yet tell you what this costs in hours or dollars. We have not measured it, and we found no published figure we could check. Sizing it is the first job of our user interviews.

Sources for this slide: Problem and workarounds: `assignments/05-conductor-brief/README.md`, Part 2A, and `docs/creative-brief.md`. The user profile comes from project documents, not interviews. No cost figure exists: the same README says "No size is put on the cost". Method to source it: ask each test user how many drafts they review a week and how long a review and a late rewrite take; multiply; report the range, not one number.

### Slide 3. Your Solution

**1:20 to 2:30 (70 s).** Brief allows 75 s. 169 words to say; 27 words on the slide.

> Here is the fix. You paste a draft. Jung AI reads it against twelve classic brand personalities, called archetypes. Sage, Hero, Rebel, Caregiver and so on. It gives back four things. The top two personalities. A score for all twelve, because nobody's copy is all one thing. The exact phrases from your draft that produced the answer. And a plain label: single, mixed or confused. Confused is said about the writing, never about the writer. This is a real screen from the working build. We pasted Jung AI's own description of itself. It read as Sage first, at 78. That is what we intend. Second was Rebel, at 58, which we did not intend. The tool pointed to three lines where we criticise other tools. That is the moment it clicks: you don't get a grade, you get the lines to look at. It does not rewrite your copy. What to change is your call. In our six test requests a full check took about 13 to 25 seconds.

Sources for this slide: Screen: a crop of `assignments/06a-wrap-your-tool/screenshots/02-completed-run.png` (real, from the running local app). Sage 78, Rebel 58, three flagged lines: `assignments/06a-wrap-your-tool/runs/resp-06-browser-sample.json`. Seconds (13.49, 16.73, 24.41): the "What ran" table in `assignments/06a-wrap-your-tool/README.md` and `runs/server-log.jsonl`.

### Slide 4. The Magic, Simplified

**2:30 to 3:10 (40 s).** Brief allows 45 s. 95 words to say; 35 words on the slide.

> The magic in one sentence: we use AI to read your copy three times, and show its evidence. Two plain safeguards make that worth trusting. Every phrase the AI quotes is checked against your text, word for word. If it is not there, it is dropped. And the label comes from a fixed written rule, so the same scores always give the same label. Why now? Until recently, software could count words and measure sentiment. Reading for personality took a senior person. This wheel is a real result: The Economist's app description, Sage at 88.

Sources for this slide: Wheel: `assignments/04-scale-and-intelligence/outputs/reports/s10-the-economist-wheel.svg`, from run `outputs/handoffs/s10-the-economist.json` (105 words of App Store text, Sage 88, Jester 22). Phrase check and label rule: `assignments/04-scale-and-intelligence/README.md`, Part 1. 307 phrases kept, 2 dropped: `assignments/04-scale-and-intelligence/runs/analysis.json`. The "why now" line is a general statement, not a measured claim.

### Slide 5. Business Model

**3:10 to 3:55 (45 s).** Brief allows 50 s. 116 words to say; 37 words on the slide.

> How does it make money? I'll be straight with you. This is a proposal, not a decision, and I have no revenue number to show. The proposal is a free single check, so anyone can try it on their own writing, and a paid plan for teams that check many drafts a week. The price is not set. Revenue is not estimated, and I won't invent a figure. The method is simple: number of teams, times seats, times price. We fill it in from ten design-partner teams. One thing we did record: in our test runs, the model cost the tool reported was under one cent per check. That is a tool report, not a bill.

Sources for this slide: No pricing, revenue or market-size figure exists anywhere in the project record, and none was sourced from outside. The free and paid split is a proposal written for this deck; the team has not decided it. Reported model cost: `assignments/04-scale-and-intelligence/runs/analysis.json`, `model_calls.cost_usd_reported_by_cli_per_request_3_calls_mean` = 0.00187 US dollars for a 3-call request; a three-reading check makes 6 or 7 calls, so under one cent as reported by the command-line tool. Not a bill. A hosted product would have a different cost.

### Slide 6. Go-to-Market Strategy

**3:55 to 4:40 (45 s).** Brief allows 50 s. 101 words to say; 40 words on the slide.

> How do we get the first ten customers? Step one: three test sessions with working brand managers. The script, the consent wording and the observation sheet are written. No session has run yet. Step two: ten design partners. In-house brand teams that have already chosen an archetype, and agency creative teams who check copy for many clients. They use it on real drafts and tell us what a check is worth. Step three: publish what we measure. A six-page site is built. An article and LinkedIn posts are drafted. Nothing is published yet. We lead with the evidence, weak spots included.

Sources for this slide: Test kit: `assignments/06a-wrap-your-tool/test-kit/`. Audience: `assignments/README.md`, fixed decisions. Site: `assignments/09-digital-presence/site/` (six pages, local only). Article and posts: `assignments/10-brand-storytelling/drafts/`. The count of ten design partners is the brief's "first 10 customers", used as a target; nobody has been approached.

### Slide 7. Competition

**4:40 to 5:20 (40 s).** Brief allows 45 s. 91 words to say; 24 words on the slide.

> Who else is here? We read three competitors' home pages. Markup AI checks every draft against brand guidelines. Jasper writes copy in a voice you set. Branding5 builds a strategy and names an archetype from what you tell it. None of them advertises reading your draft and naming its personality with the evidence. Two cautions. We placed them from their own sites. We did not try the tools. And our display is easy to copy. The lasting advantage would be reference data checked against several strategists. That work is not done.

Sources for this slide: Matrix: `assignments/06a-wrap-your-tool/positioning-matrix.svg`. Home pages read on 30 November 2026: `assignments/05-conductor-brief/checks/competitor-headings.json`. Two placements (Jasper, Branding5) are marked uncertain in `assignments/06a-wrap-your-tool/README.md`, Part 3. "Easy to copy" and "calibration not done": `assignments/05-conductor-brief/README.md`, Part 6B.

### Slide 8. Development Plan

**5:20 to 5:55 (35 s).** Brief allows 40 s. 85 words to say; 40 words on the slide.

> Where are we? A working prototype. Nina wrote the strategy, drew the screens, and built the first version as an automated system. For this course we built a scorer with three AI assistants working together, and ran it on real copy from 37 known brands. Sixty-one runs. All sixty-one finished. Fifty of them in under three minutes. There is a local screen and a six-page site. Still to build: tests with real users, labels from several strategists, and public hosting. Launch dates are not set.

Sources for this slide: 61 of 61 requests finished and passed the contract check; 37 distinct brands; 50 requests in 169.98 seconds, four at a time: `assignments/04-scale-and-intelligence/runs/analysis.json` (`requests`, `timing_by_stage.s50`). Diagram: `docs/architecture/05-tested-assignment-workflow.svg`. v1 is Nina's n8n workflow (`assignments/07-brand-strategy-and-naming/README.md`, brand story); say "automated system" to this audience. No timeline exists in the record, so no date is shown.

### Slide 9. Proof of Concept

**5:55 to 7:10 (75 s).** Brief allows 75 s. 192 words to say; 34 words on the slide.

> Here is the proof, and the honest part. [If the demo is live: press Try a sample, then Analyze.] It runs. Sixty-one of sixty-one test runs finished and passed our format check. Now quality. For 37 brands we compared our top personality with the label one strategist, Nina, gave the brand. They matched for 15 of 37. Her label was in our top two for 18. That is agreement with one person's reading. It is not accuracy. Then repeatability. We read twelve texts three times each. The top personality held for 8 of 12. The label held for only 5 of 12. Scores moved by a median of 22.5 points. The tool also leans toward one personality, Creator. It put Creator on top for 9 of 37 brands. So we changed the product. Every check now reads three times and shows the range, as on this screen. You see how far to trust a result before you act on it. We are also considering a second measurement that gives the same answer every time, by comparing a draft with a brand's own published copy. That is under consideration. It is not decided.

Sources for this slide: All counts: `assignments/04-scale-and-intelligence/runs/analysis.json`. `agreement_with_reference_labels`: top_matches_reference 15 of 37 brands, reference_in_top_two 18 of 37, note "Agreement with one strategist's labels ... Not accuracy." `consistency`: 12 texts, 3 runs each, same_top_archetype_all_3 = 8, same_label_all_3 = 5, median_largest_score_swing = 22.5. `tool_top_archetype_counts.Creator` = 9. Screen: crop of `assignments/06a-wrap-your-tool/screenshots/02-completed-run.png`. Three readings: `assignments/06a-wrap-your-tool/app/engine.py`; whether the middle of three readings is itself steady has not been measured. In the seven three-reading results saved so far (three in `06a-wrap-your-tool/runs/`, four in `06b-build-the-recipe/logs/handoffs/`) four were steady and three were not. Deterministic, corpus-grounded measurement: `docs/consistency-second-axis.md`, decisions open. Live demo fallback: this slide's image, and `assignments/06a-wrap-your-tool/runs/resp-06-browser-sample.json`.

### Slide 10. The Ask

**7:10 to 7:40 (30 s).** Brief allows 30 s. 64 words to say; 39 words on the slide.

> So, the ask. Three brand managers, one hour each, to test it. Two or three strategists to label 179 real excerpts, so we can measure agreement properly. And a decision on hosting and privacy. I am not naming a funding amount today. It is not set. Your next step: bring one paragraph of your own copy, and see who it sounds like. Thank you.

Sources for this slide: 179 verified excerpts: `assignments/03-data-pipeline/data/quality-report.json` and `assignments/06b-build-the-recipe/data/verified/`. Multi-strategist labels and user sessions are NOT DONE: needs a person (`assignments/05-conductor-brief/README.md`, `assignments/06a-wrap-your-tool/README.md`). Hosting and privacy questions: `assignments/06a-wrap-your-tool/README.md`, "Tool URL". No funding figure exists in the record.

---

## The brief's pre-presentation checklist

| Item | State |
|---|---|
| Practiced and timed under 8 minutes | NOT DONE: needs a person |
| Zero jargon, tested on a non-technical friend or family member | NOT DONE: needs a person |
| Visual representation visible on screen | Done: slides 3, 4, 7, 8 and 9 use real artifacts |
| Clear problem statement in the first minute | Done: slide 2 starts at 0:15 |
| Business model explained | Partly: proposed, with no price or revenue figure |
| Specific ask on final slide | Done: slide 10 |
| 30-point minimum font throughout | Done: checked by script |
| Camera on and screen share tested on Teams | NOT DONE: needs a person |
| Audio tested | NOT DONE: needs a person |
| Demo tested on the presenting computer | NOT DONE: needs a person. To try the live demo: `cd assignments/06a-wrap-your-tool` then `python3 app/server.py`, open `http://127.0.0.1:5707/`, stop with Ctrl+C. It needs Claude Code signed in. |
| PDF named `YourName_MadisonPitch.pdf` | NOT DONE: needs a person |
| Submitted to Canvas | NOT DONE: needs a person |

## How the deck was checked

- Opened in headless Chrome at 1280 by 720. All 10 slides were captured as screenshots and looked at.
- A check built into the file (`slides.html?check`) measured every slide: no slide overflows, no element is cut off, no image is missing, and the smallest slide text is 40 px.
- Every image path in the file was tested and exists.
- Words per slide: 37, 46, 27, 35, 37, 40, 24, 40, 34, 39. Words to say per slide: 33, 162, 169, 95, 116, 101, 91, 85, 192, 64.
- Not checked: a real projector, Teams screen share, other browsers. If Source Serif 4 is not installed, headings fall back to Georgia.

---

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Complete Pitch Delivery (30): all components, within 8 minutes, non-technical, professional live delivery | NOT DONE: needs a person | All ten components are written and timed on paper. Nobody has delivered it. |
| Problem / Solution Clarity (15) | Partly | Problem and solution are stated without jargon and tied together. The pain is not quantified. Not tested on a listener. |
| Business Viability (15): model, monetization, target market, go-to-market | Partly | Target user and a go-to-market plan are real. Pricing is a proposal; price and revenue are marked not yet sourced. |
| Proof of Concept (10) | Done | Real screens from the running local build and measured results, with the weak results shown. Stage stated: working prototype, local only. |
| Presentation Quality (10): design, 30-point minimum, visuals over text, live delivery, audio, screen share | Partly | Deck design and font size done and checked. Delivery, audio and screen share: NOT DONE: needs a person. |
| Excellence Score (20), relative to peers | NOT DONE: needs a person | Comparative, and it depends on live delivery. Not claimed. |
| 10/20/30 rule: 10 slides, 8 minutes, 30-point font | Partly | 10 slides and 30 points done. 8 minutes holds on paper only. |
| Slides uploaded as PDF, `YourName_MadisonPitch.pdf` | NOT DONE: needs a person | Export steps are above. No PDF is kept in this repository. |
| Camera on, slides shared, audio clear | NOT DONE: needs a person | |

### Sources

- Strategy and wireframes: Nina. Project lead: Nik Bear Brown. Fixed decisions: [`../README.md`](../README.md).
- Measured numbers: [`../04-scale-and-intelligence/runs/analysis.json`](../04-scale-and-intelligence/runs/analysis.json), [`../06a-wrap-your-tool/runs/`](../06a-wrap-your-tool/runs/), [`../06b-build-the-recipe/logs/run-log.md`](../06b-build-the-recipe/logs/run-log.md).
- Slide images: [`../06a-wrap-your-tool/screenshots/`](../06a-wrap-your-tool/screenshots/), [`../04-scale-and-intelligence/outputs/reports/s10-the-economist-wheel.svg`](../04-scale-and-intelligence/outputs/reports/s10-the-economist-wheel.svg), [`../06a-wrap-your-tool/positioning-matrix.svg`](../06a-wrap-your-tool/positioning-matrix.svg), [`../../docs/architecture/05-tested-assignment-workflow.svg`](../../docs/architecture/05-tested-assignment-workflow.svg), [`../08-visual-identity-and-wireframes/logos/`](../08-visual-identity-and-wireframes/logos/).
- Positioning and the one-thing claim: [`../05-conductor-brief/README.md`](../05-conductor-brief/README.md).
- Open direction: [`../../docs/consistency-second-axis.md`](../../docs/consistency-second-axis.md), [`../../agents/README.md`](../../agents/README.md).
