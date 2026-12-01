# Run log: Jung AI recipe

Written by `pipeline/run_recipe.py`. The same events, one JSON object per line, are in `run-log.jsonl`.

**Run started** 2026-11-30T22:55:02. Recipe `recipe_jung-ai.md`, config `brand_config.json`. Conductor: Claude Code running pipeline/run_recipe.py. Model: `claude-haiku-5-5`. Model-call budget: 34.


### PHASE GATE 0 | Judgment type: PA | PASSED

Pipeline approval before the run (2026-11-30T22:55:02)

| Automatic check | Result |
|---|---|
| planned model calls (28) fit the budget (34) | pass |
| nothing is fetched from outside in this run | pass |
| nothing is published, posted or sent by this run | pass |

- Conductor decision: **continue** (conductor (Claude Code), from the automatic checks only).
- Human decision: **given before the run: the project owner asked for this run, on the saved data, inside a shared budget of 60 model calls**.

- `22:55:02` **Step 1.1** (layer 1): copied the saved capture; no network request made.
  `{"source": "home_page", "output": "data/raw/home_page/home_page-as-received-2026-11-30.jsonl", "records": 84, "collected_on": "2026-11-30", "collector_status": "ok", "sha1": "0c2832e3be58"}`
- `22:55:02` **Step 1.2** (layer 1): copied the saved capture; no network request made.
  `{"source": "app_store", "output": "data/raw/app_store/app_store-as-received-2026-11-30.jsonl", "records": 75, "collected_on": "2026-11-30", "collector_status": "ok", "sha1": "e6945061cc09"}`
- `22:55:02` **Step 1.3** (layer 1): copied the saved capture; no network request made.
  `{"source": "rss_feed", "output": "data/raw/rss_feed/rss_feed-as-received-2026-11-30.jsonl", "records": 42, "collected_on": "2026-11-30", "collector_status": "ok", "sha1": "f671d6a5f893"}`

### PHASE GATE 1 | Judgment type: IJ | FLAGGED

Ingest: did we get what we expected? (2026-11-30T22:55:02)

| Automatic check | Result |
|---|---|
| home_page: 84 raw records, at least 25 expected | pass |
| app_store: 75 raw records, at least 25 expected | pass |
| rss_feed: 42 raw records, at least 25 expected | pass |
| every raw record names its brand, its source URL and its fetch date | pass |

Flags for a person:
- The captures are from one day (2026-11-30, a sale weekend). Several home pages lead with offers.

- Conductor decision: **continue, flags carried into the report** (conductor (Claude Code), from the automatic checks only).
- Human decision: **not given: needs a person**.

- `22:55:02` **Step 2.1** (layer 2): applied the quality gate to every raw record.
  `{"source": "home_page", "output": "data/verified/home_page/records.jsonl", "verified": 77, "rejects": "data/raw/rejected/home_page/rejected.jsonl", "rejected": 7, "rejected_by_reason": {"empty: no copy could be read from the page": 2, "language: does not look like English": 1, "too short: under 20 words": 4}}`
- `22:55:02` **Step 2.2** (layer 2): applied the quality gate to every raw record.
  `{"source": "app_store", "output": "data/verified/app_store/records.jsonl", "verified": 71, "rejects": "data/raw/rejected/app_store/rejected.jsonl", "rejected": 4, "rejected_by_reason": {"language: does not look like English": 1, "reviewed by hand: not the brand's own text": 3}}`
- `22:55:02` **Step 2.3** (layer 2): applied the quality gate to every raw record.
  `{"source": "rss_feed", "output": "data/verified/rss_feed/records.jsonl", "verified": 31, "rejects": "data/raw/rejected/rss_feed/rejected.jsonl", "rejected": 11, "rejected_by_reason": {"language: does not look like English": 3, "reviewed by hand: not the brand's own text": 6, "too short: under 20 words": 2}}`

### PHASE GATE 2 | Judgment type: IJ | FLAGGED

GIGO gate: does the data meet the quality standard? (2026-11-30T22:55:02)

| Automatic check | Result |
|---|---|
| home_page: 77 verified records, at least 25 needed | pass |
| app_store: 71 verified records, at least 25 needed | pass |
| rss_feed: 31 verified records, at least 25 needed | pass |
| every verified record has brand, reference archetype, https source URL, fetch date and text | pass |
| every verified text is 20 to 120 words | pass |
| no two verified records share the same text | pass |
| the verified set is the same 179 records Assignment 3 produced | pass |

Flags for a person:
- 9 records were ruled out by a person reading publisher names (data/raw/manual-exclusions.json). The other publishers were not checked beyond the name.

- Conductor decision: **continue, flags carried into the report** (conductor (Claude Code), from the automatic checks only).
- Human decision: **not given: needs a person**.

- `22:55:02` **Step 3.0** (layer 3): picked the records to score.
  `{"seed": 7375, "picked": [{"record_id": "four-seasons--home_page--1", "reference_archetype": "Ruler", "words": 108}, {"record_id": "virgin--home_page--1", "reference_archetype": "Rebel", "words": 94}, {"record_id": "canva--app_store--1", "reference_archetype": "Creator", "words": 119}, {"record_id": "hallmark--rss_feed--1", "reference_archetype": "Caregiver", "words": 83}]}`
- `22:55:25` **Step 3.1** (layer 3): read three times, combined, coached.
  `{"record_id": "four-seasons--home_page--1", "output": "logs/handoffs/four-seasons--home_page--1.json", "status": "ok", "seconds": 22.93, "readings_ok": 3, "label": "Confused", "top_two": [["Ruler", 64], ["Caregiver", 52]], "per_reading": [["Lover", 62, "Confused"], ["Caregiver", 72, "Mixed"], ["Ruler", 64, "Confused"]], "stability": "unsteady", "largest_swing": 32, "contract_check_passed": true, "error": null}`
- `22:55:46` **Step 3.2** (layer 3): read three times, combined, coached.
  `{"record_id": "virgin--home_page--1", "output": "logs/handoffs/virgin--home_page--1.json", "status": "ok", "seconds": 21.18, "readings_ok": 3, "label": "Confused", "top_two": [["Caregiver", 38], ["Everyman", 35]], "per_reading": [["Caregiver", 38, "Confused"], ["Caregiver", 42, "Confused"], ["Caregiver", 38, "Confused"]], "stability": "steady", "largest_swing": 14, "contract_check_passed": true, "error": null}`
- `22:56:05` **Step 3.3** (layer 3): read three times, combined, coached.
  `{"record_id": "canva--app_store--1", "output": "logs/handoffs/canva--app_store--1.json", "status": "ok", "seconds": 19.51, "readings_ok": 3, "label": "Single", "top_two": [["Creator", 82], ["Magician", 62]], "per_reading": [["Creator", 72, "Mixed"], ["Creator", 84, "Single"], ["Creator", 82, "Single"]], "stability": "unsteady", "largest_swing": 22, "contract_check_passed": true, "error": null}`
- `22:56:26` **Step 3.4** (layer 3): read three times, combined, coached.
  `{"record_id": "hallmark--rss_feed--1", "output": "logs/handoffs/hallmark--rss_feed--1.json", "status": "ok", "seconds": 20.45, "readings_ok": 3, "label": "Single", "top_two": [["Everyman", 72], ["Caregiver", 42]], "per_reading": [["Everyman", 75, "Single"], ["Everyman", 72, "Single"], ["Everyman", 70, "Single"]], "stability": "steady", "largest_swing": 20, "contract_check_passed": true, "error": null}`

### PHASE GATE 3 | Judgment type: TO | FLAGGED

Tool output review: can the AI output be used? (2026-11-30T22:56:26)

| Automatic check | Result |
|---|---|
| every picked record finished (status ok) | pass |
| every result passes the independent contract check | pass |
| every quoted phrase is in the copy word for word | pass |
| all three readings finished for every record | pass |

Flags for a person:
- 2 of 4 results are not steady across the three readings: four-seasons--home_page--1, canva--app_store--1. Each is reported as a leaning, with its spread.
- Top archetypes in this batch: Caregiver 1, Creator 1, Everyman 1, Ruler 1. Too few records to judge a lean toward one archetype.

- Conductor decision: **continue, flags carried into the report** (conductor (Claude Code), from the automatic checks only).
- Human decision: **not given: needs a person**.

- `22:56:26` **Step 4.1** (layer 4): wrote the report and one wheel per record.
  `{"output": "logs/reports/jung-ai-copy-test-report-2026-11-30.md", "files": ["jung-ai-copy-test-report-2026-11-30.md", "four-seasons-home_page-1-wheel.svg", "virgin-home_page-1-wheel.svg", "canva-app_store-1-wheel.svg", "hallmark-rss_feed-1-wheel.svg"]}`

### PHASE GATE 4 | Judgment type: TO | FLAGGED

Report review before it reaches the user (2026-11-30T22:56:26)

| Automatic check | Result |
|---|---|
| the report has a section for every scored record | pass |
| every score in the summary table equals the saved result | pass |
| every result that is not steady says so in the report | pass |
| the report holds no raw JSON | pass |

Flags for a person:
- A person has not read the report. It must not go to a brand team until someone has.
- The intended archetype in each section is the reference label from Nina's board, not the brand's own stated intent.

- Conductor decision: **continue, flags carried into the report** (conductor (Claude Code), from the automatic checks only).
- Human decision: **not given: needs a person**.


**Run ended** 2026-11-30T22:56:26: finished: all four layers ran. Model calls logged: 28 (`logs/model-calls.jsonl`).
