# Assignment 6B: Build the Recipe

**Worked with Jung AI as the project. 100 points maximum. Board sections follow the brief in order.**

## Summary

- `brand_config.json` is the Conductor Brief in machine-readable form: valid JSON, every required field filled, seven phase gates covering all five judgment types.
- `data/verified/` holds 179 records that passed the quality gate, in one folder per source: 77 home page, 71 App Store, 31 RSS. Its README lists the gate and all 22 rejections.
- `recipe_jung-ai.md` follows the brief's template: four layers, an executive summary, typed gates, typed TODOs and a conductor note.
- The pipeline ran end to end on 30 November 2026: four layers, five gates logged, four real records each read three times, 28 model calls, one report in `logs/reports/`. Two of the four results were not steady, and the report says so.
- **Human sign-off at gates 1 to 4 is NOT DONE: needs a person.** The conductor went on from the automatic checks. Only the approval to run (gate 0) came from a person.

Files in this folder:

| File | What it is |
|---|---|
| `README.md` | This document |
| `brand_config.json` | The config. Read by the runner. |
| `recipe_jung-ai.md` | The recipe file, in the brief's template |
| `pipeline/run_recipe.py` | The conductor's script: moves data between layers, checks the gates, writes the log |
| `pipeline/report.py` | Writes the report, the wheels and the readable run log |
| `data/raw/` | The three captures as received (201 records), the hand-review list, and `rejected/` with a reason for each of the 22 |
| `data/verified/` | 179 verified records in three folders, `README.md`, `verification-summary.json` |
| `logs/run-log.md`, `logs/run-log.jsonl` | The run log: every step and the decision at every gate |
| `logs/reports/` | The output report and four wheel pictures |
| `logs/reports-listing.md` | A listing of `logs/reports/` after the run, in place of a folder screenshot |
| `logs/handoffs/` | The full saved result for each of the four records |
| `logs/model-calls.jsonl` | One line per model call: 28 calls, all finished |
| `logs/run-log-data-only.md` | A later check of layers 1 and 2 only, with no model call |

Code is reused, not copied. The gate rules come from `../03-data-pipeline/scripts/clean.py`. The three agents, their prompts and the label rule come from `../04-scale-and-intelligence/pipeline/`. The three-readings step comes from `../06a-wrap-your-tool/app/engine.py`.

```bash
cd assignments/06b-build-the-recipe
python3 pipeline/run_recipe.py --data-only   # layers 1 and 2, no model call
python3 pipeline/run_recipe.py               # all four layers, 28 model calls
```

---

## The Framework: Four Layers, Three Contracts, Five Judgment Types

How the brief's framework maps onto this folder:

| Layer | Location here | What lives here | Contract at the hand-off |
|---|---|---|---|
| External sources | Brand home pages, Apple's search API, podcast feeds | Other people's pages. Never trusted as they come. | Ingest contract: gate 1 |
| `data/raw/` | `data/raw/<source>/` | 201 records as received on 30 November 2026 | GIGO gate: gate 2 |
| `data/verified/` | `data/verified/<source>/` | 179 records that passed | Tool output review: gate 3 |
| `logs/reports/` | `logs/reports/` | The report and wheels, with the run log beside them | Report review: gate 4 |

| Judgment type | Where it is used |
|---|---|
| PA, Pipeline Approval | Gate 0, before anything runs |
| IJ, Ingest Judgment | Gates 1 and 2 |
| TO, Tool Output Review | Gates 3 and 4 |
| PF, Pipeline Failure | Any step: the model is unreachable, the budget is used up, a step crashes |
| EI, Exception Intervention | Any step: a case the recipe cannot settle |

---

## Core Requirements (80 Points): Make It Conductor-Ready

## Part 1: The brand_config.json (25 points)

File: [`brand_config.json`](brand_config.json). It parses as JSON (checked with Python's `json` module).

**How each field maps to the Conductor Brief** (`../05-conductor-brief/README.md`):

| Field | From | Value, in short |
|---|---|---|
| `tool_summary` | Part 1 | The one sentence, word for word |
| `primary_user.role` | Part 2A | Brand manager at an organization that has already chosen its archetype |
| `primary_user.situation` | Part 2A | A draft is about to go out and they need to know whether it still sounds like the brand |
| `primary_user.workaround` | Part 2A | Their own read, a senior colleague's read, or a chatbot's single label |
| `data_sources` (3) | Part 3 | Brand home pages, App Store listings, RSS feeds. Each has `local_path`, `record_type`, `update_freq` and `quality_gate`. |
| `phase_gates` (7) | Parts 4 and 5 | Gates 0 to 4, plus pipeline failure and exception. Each has good, bad, response and judgment type. |
| `one_thing` | Part 6B | The statement, word for word |
| `conductor_note` | New | One sentence about the sale-weekend data |

**Judgment types named:** PA, IJ, IJ, TO, TO, PF, EI. All five types appear.

**Two blocks beyond the brief's format.** They are marked as extra inside the file.

- `brand`: Jung AI's own brand facts from Assignments 7 and 8. Primary archetype Sage, secondary Caregiver, the two shadows to watch, the key thought, the tone, the eight palette colors and the two typefaces. The brief's config describes the tool, so the brand facts sit in their own block and do not replace any required field.
- `run_settings`: the numbers the runner reads, such as the seed, records per source and readings per record. `verified_records` on each data source is also an added field.

**Fields left "TO BE DECIDED".** No true value exists yet, so none was made up:

| Field | Why it is open |
|---|---|
| `data_sources[0].update_freq`, `[1].update_freq`, `[2].update_freq` | The data was collected once, on 30 November 2026. No refresh schedule is set. Re-collecting sends requests to other people's sites and needs the owner's approval. |
| `brand.name_status` | "Jung AI" is a working name until a trademark attorney reviews it (Assignment 7) |
| `brand.public_url` | Nothing is deployed. Deployment is the owner's decision. |
| `run_settings.lean_toward_one_archetype_line` | Nobody has set how lopsided a batch may be before a person looks |
| `run_settings.label_for_weak_results` | "Confused" or "insufficient evidence" for weak results. Proposed in `../../agents/`, not adopted. |
| `run_settings.steadiness_target` | Assignment 2's target was not met and has not been re-set |

Also to know: the thresholds in `run_settings` (25 records, 30% rejects, 40 words, the 50 and 15 of the label rule) are starting values. They are filled in, and none is calibrated.

**Appendix.** The file is the appendix. It is short enough to read in place.

---

## Part 2: The Verified Data Folder (20 points)

The folder's own README is [`data/verified/README.md`](data/verified/README.md). In the brief's form:

```text
data/verified/
  home_page/   -- 77 records | collected 2026-11-30 | What a reference brand says on its own public page
  app_store/   -- 71 records | collected 2026-11-30 | How a reference brand describes its own app
  rss_feed/    -- 31 records | collected 2026-11-30 | How a reference brand describes its own podcast
  README.md
```

**Quality gate applied to `home_page/`** (and to the other two): a record passes only if it is not on the hand-review list; has text; names its brand, has a source URL and a real `YYYY-MM-DD` fetch date; has a reference archetype that is one of the 12; is 20 to 120 words; holds no cookie, JavaScript or block-page wording; looks like English; and repeats no other record's text. For `app_store/` and `rss_feed/` the hand-review list matters most: a person read every seller and publisher name.

**Records rejected and why** (`data/verified/verification-summary.json`):

| Source | Raw | Verified | Rejected | Why |
|---|---|---|---|---|
| `home_page` | 84 | 77 | 7 | 4 too short, 2 empty, 1 not English |
| `app_store` | 75 | 71 | 4 | 3 not the brand's own app (found by hand), 1 not English |
| `rss_feed` | 42 | 31 | 11 | 6 not the brand's own show (found by hand), 3 not English, 2 too short |
| **Total** | **201** | **179** | **22** | |

Checked against the brief:

| "Verified" means | Met? |
|---|---|
| One subfolder per data source in the Data Contract | Yes, three |
| At least 25 verified records per source | Yes: 77, 71, 31 |
| A README.md with record count, last update date and gate applied | Yes |
| Only records that passed the gate | Yes. The raw files and the rejects are under `data/raw/`. |

Two things to be plain about:

- **The gate was re-run here, on the saved captures.** Nothing was fetched again. The run then checked that the result is the same 179 records Assignment 3 produced, and it is.
- **"Verified" does not mean every publisher was confirmed.** Nine wrong ones were caught by reading names. The rest were checked by name and description only.

---

## Part 3: The Recipe File (25 points)

File: [`recipe_jung-ai.md`](recipe_jung-ai.md). A student renames it `recipe_[LastName].md`.

| The brief's required structure | In the recipe |
|---|---|
| Executive summary, 3 to 5 sentences | Five sentences: what it does, who runs it, how often, what a good run produces |
| Pipeline steps, one entry per step, by layer | Layer 1: steps 1.1 to 1.4. Layer 2: step 2.1. Layer 3: steps 3.0 to 3.3. Layer 4: step 4.1. |
| Phase gates after each layer, with good, bad, response and judgment type | Gate 1 [IJ], gate 2 [IJ], gate 3 [TO], gate 4 [TO], plus gate 0 [PA] before the run, and [PF] and [EI] for any step |
| TODO items, typed | Inline at the step they belong to, and 14 open ones at the end. Each open one says what is blocking it. |
| Conductor note, one paragraph | Present |

Open TODOs by type: DATA SOURCE 2, DEFINE 5, DEV 2, APPROVE 3, REPORT FIELD 2.

**On the standardization rules.** The brief says to read them in the recipes folder README. That folder (github.com/nikbearbrown/madison, `recipes/`) was read on 30 November 2026. It has no `README.md`. The rules are in `cowork_recipe_standardize.md`. Three were applied: every TODO is typed, every gate has a specific test, and the report step names its sections, its reader and the decision it supports. Its section layout differs from this brief's template. Where they differ, the brief's template was followed. Whether this recipe would pass that file's full audit was not tested.

---

## Part 4: The Pipeline Run (10 points)

**Run date:** 30 November 2026, 22:55:02 to 22:56:26 local time (84 seconds).

**How you ran it:** Claude Code as conductor, running `python3 pipeline/run_recipe.py`. The script reads `brand_config.json`, runs the four layers in order, checks each gate and writes the log. Model calls went through `claude -p` with `--model claude-haiku-5-5`, as in Assignment 4: 28 calls, all finished, none retried (`logs/model-calls.jsonl`).

**What ran in each layer:**

| Layer | What happened | Result |
|---|---|---|
| 1. External sources to `data/raw/` | The three saved captures were copied in. **No network request was made.** | 84, 75 and 42 records |
| 2. `data/raw/` to `data/verified/` | The quality gate ran on all 201 records | 179 verified, 22 rejected with reasons |
| 3. Tool | Four records picked with a fixed seed. Each read three times, combined by rule, then coached. | 4 results, all passed the contract check |
| 4. `logs/reports/` | One report and four wheels written | 5 files |

**One thing to be plain about layer 1.** The brief says to run "from external sources". This run starts from the captures those sources returned on 30 November 2026. Fetching again would send a third round of requests to 96 brand sites in one day, and Assignment 3's rule is collect once, reuse. A fresh fetch is an open `TODO: APPROVE` in the recipe.

**What happened at each phase gate** (`logs/run-log.md`):

| Gate | Type | Automatic checks | Outcome | Conductor's decision | Human decision |
|---|---|---|---|---|---|
| 0. Approval before the run | PA | 3 of 3 pass: 28 planned calls fit the budget of 34, nothing fetched, nothing sent | Passed | Continue | **Given before the run:** the project owner asked for this run, on the saved data, inside a shared budget of 60 model calls |
| 1. Ingest | IJ | 4 of 4 pass | Flagged: the data is from one sale weekend | Continue, flag carried forward | Not given: needs a person |
| 2. GIGO gate | IJ | 7 of 7 pass | Flagged: publishers were checked by name only, apart from the 9 ruled out | Continue, flag carried forward | Not given: needs a person |
| 3. Tool output review | TO | 4 of 4 pass | Flagged: 2 of 4 results not steady | Continue. Both are marked "Not steady" in the report. | Not given: needs a person |
| 4. Report review | TO | 4 of 4 pass | Flagged: no person has read the report | Continue. The report is not sent anywhere. | Not given: needs a person |

No gate hit a hard stop. PF and EI did not fire: no step failed, and no case came up that the recipe could not settle.

**The gates fired, and the people did not.** Each gate's checks ran and were logged. A judgment type names a human decision, and at gates 1 to 4 no human made one. The log says so at each gate. The report must not go to a brand team until a person has done gate 4.

**Output produced:** [`logs/reports/jung-ai-copy-test-report-2026-11-30.md`](logs/reports/jung-ai-copy-test-report-2026-11-30.md). It shows, for four real pieces of brand copy, the label, the top two archetypes with the range of their three readings, the whole blend, the quoted phrases, the lines pulling away from the reference archetype, and whether the reading was steady.

| Brand (source) | Label | Top (range) | Second (range) | Three readings | Reference | Match |
|---|---|---|---|---|---|---|
| Four Seasons (home page) | Confused | Ruler 64 (60 to 66) | Caregiver 52 (52 to 72) | **Not steady** | Ruler | Partial |
| Virgin (home page) | Confused | Caregiver 38 (38 to 42) | Everyman 35 (35 to 35) | Steady | Rebel | No match |
| Canva (App Store) | Single | Creator 82 (72 to 84) | Magician 62 (55 to 62) | **Not steady** | Creator | Match |
| Hallmark (RSS) | Single | Everyman 72 (70 to 75) | Caregiver 42 (30 to 50) | Steady | Caregiver | Partial |

Four records is far too few to say anything about the tool in general. The numbers that describe the tool are still the Assignment 4 ones: the label held on three runs for 5 of 12 texts, and the top archetype matched Nina's label for 15 of 37 brands.

**Listing of `logs/reports/` after the run** (in place of a screenshot; the same listing is in `logs/reports-listing.md`):

| File | Bytes | Modified |
|---|---|---|
| `canva-app_store-1-wheel.svg` | 6,877 | 2026-11-30 22:56:26 |
| `four-seasons-home_page-1-wheel.svg` | 6,900 | 2026-11-30 22:56:26 |
| `hallmark-rss_feed-1-wheel.svg` | 6,886 | 2026-11-30 22:56:26 |
| `jung-ai-copy-test-report-2026-11-30.md` | 21,989 | 2026-11-30 22:56:26 |
| `virgin-home_page-1-wheel.svg` | 6,780 | 2026-11-30 22:56:26 |

A real folder screenshot is **NOT DONE: needs a person**.

**What surprised you:**

1. **Three readings of one text named three different archetypes.** The Four Seasons excerpt read Lover 62, then Caregiver 72, then Ruler 64. The middle-score rule then put Ruler on top, though Ruler led in only one reading of three. The recipe had expected disagreement between two candidates, not three. **The recipe was updated:** the conductor note now says that when three readings name three archetypes, the conclusion is "this text does not lean clearly", not whichever name landed in the middle. The code was not changed. The report already marks the result "Not steady" and shows all three readings.
2. **A text can be steady and still be a weak reading.** The Virgin excerpt gave the same answer three times: Confused, with nothing above 42. Steady does not mean strong. The page that day was mostly offers. This is the case the `agents/` proposal would label "insufficient evidence". The recipe lists it as an open `TODO: DEFINE`.
3. **A "Single" label can hide a change of label.** The Canva result is Single on the middle scores, but one of its three readings was Mixed. Gate 3 flagged it because a label changed, which is what it should do.

One more thing to be plain about: the runner and the config were written first, and the recipe's wording was finished after the run, when the conductor note was updated. The gates in the recipe are the gates the run log shows. After the recipe was finished, layers 1 and 2 were run once more with no model call (`logs/run-log-data-only.md`). Gates 0 to 2 gave the same results.

**Appendices.** Run log: [`logs/run-log.md`](logs/run-log.md). Output report: the file above.

---

## Excellence Scale (20 points)

Comparative, so not claimed. What exists: the config, the recipe and the brief say the same things in the same words; the recipe ran; and every open decision is typed with what blocks it.

---

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Part 1: brand_config.json (25): all fields populated, judgment types named, consistent with brief | Partly | Valid JSON, all required fields filled, five judgment types named. Three `update_freq` values and five added fields read "TO BE DECIDED" because no true value exists. |
| Part 2: Verified data folder (20): 25+ records per source, README documents gates and rejections | Done | 77, 71 and 31 records. README and summary file present. Publishers were checked by name only, apart from the 9 ruled out. |
| Part 3: Recipe file (25): all four layers, executive summary, every phase gate typed | Done | In the brief's template. 14 open TODOs, each typed and with its blocker. Not audited against the Madison standardization file. |
| Part 4: Pipeline run (10): runs end to end, gate decisions logged, one output report | Partly | Ran through all four layers with five gates logged and a report written. Layer 1 reused the saved captures and fetched nothing. Human decisions at gates 1 to 4: NOT DONE: needs a person. |
| Excellence Scale (20) | Partly | Comparative |
| Checklist: brand_config.json, valid JSON, submitted separately | Partly | The file is ready. Submitting it in Canvas needs a person. |
| Checklist: data/verified/ folder with README | Done | |
| Checklist: recipe file, submitted separately | Partly | The file is ready. A student renames it and submits it. |
| Checklist: run log, gate decisions, one output report | Done | `logs/run-log.md`, `logs/reports/` |
| Checklist: screenshot of logs/reports/ | NOT DONE: needs a person | A listing stands in for it: `logs/reports-listing.md` |
| Checklist: PDF with all four parts and appendices | NOT DONE: needs a person | Markdown only in this repository |
| Deduction: phase gates missing judgment types (-10) | Does not apply | Every gate is typed |
| Deduction: config or recipe not submitted as a separate file (-20 each) | Applies until a person submits them | Both exist as separate files here |
| Figma board | NOT DONE: needs a person | Each section is laid out to be placed on a board as is |

### Sources

- The Conductor Brief: `../05-conductor-brief/README.md`
- Data and gate rules: `../03-data-pipeline/data/raw/`, `../03-data-pipeline/scripts/clean.py`, `../03-data-pipeline/data/quality-report.json`
- Agents, prompts, label rule, contract checker: `../04-scale-and-intelligence/pipeline/`
- Measured consistency and agreement: `../04-scale-and-intelligence/runs/analysis.json`
- Three-readings step: `../06a-wrap-your-tool/app/engine.py`
- Brand facts: `../07-brand-strategy-and-naming/README.md`, `../08-visual-identity-and-wireframes/README.md`
- Recipe rules: https://github.com/nikbearbrown/madison/tree/main/recipes (read 30 November 2026)
