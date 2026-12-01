# Run log: Jung AI recipe

Written by `pipeline/run_recipe.py`. The same events, one JSON object per line, are in `run-log.jsonl`.

**Run started** 2026-11-30T23:03:08. Recipe `recipe_jung-ai.md`, config `brand_config.json`. Conductor: Claude Code running pipeline/run_recipe.py. Model: `claude-haiku-5-5`. Model-call budget: 34.


### PHASE GATE 0 | Judgment type: PA | PASSED

Pipeline approval before the run (2026-11-30T23:03:08)

| Automatic check | Result |
|---|---|
| planned model calls (28) fit the budget (34) | pass |
| nothing is fetched from outside in this run | pass |
| nothing is published, posted or sent by this run | pass |

- Conductor decision: **continue** (conductor (Claude Code), from the automatic checks only).
- Human decision: **given before the run: the project owner asked for this run, on the saved data, inside a shared budget of 60 model calls**.

- `23:03:08` **Step 1.1** (layer 1): copied the saved capture; no network request made.
  `{"source": "home_page", "output": "data/raw/home_page/home_page-as-received-2026-11-30.jsonl", "records": 84, "collected_on": "2026-11-30", "collector_status": "ok", "sha1": "0c2832e3be58"}`
- `23:03:08` **Step 1.2** (layer 1): copied the saved capture; no network request made.
  `{"source": "app_store", "output": "data/raw/app_store/app_store-as-received-2026-11-30.jsonl", "records": 75, "collected_on": "2026-11-30", "collector_status": "ok", "sha1": "e6945061cc09"}`
- `23:03:08` **Step 1.3** (layer 1): copied the saved capture; no network request made.
  `{"source": "rss_feed", "output": "data/raw/rss_feed/rss_feed-as-received-2026-11-30.jsonl", "records": 42, "collected_on": "2026-11-30", "collector_status": "ok", "sha1": "f671d6a5f893"}`

### PHASE GATE 1 | Judgment type: IJ | FLAGGED

Ingest: did we get what we expected? (2026-11-30T23:03:08)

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

- `23:03:08` **Step 2.1** (layer 2): applied the quality gate to every raw record.
  `{"source": "home_page", "output": "data/verified/home_page/records.jsonl", "verified": 77, "rejects": "data/raw/rejected/home_page/rejected.jsonl", "rejected": 7, "rejected_by_reason": {"empty: no copy could be read from the page": 2, "language: does not look like English": 1, "too short: under 20 words": 4}}`
- `23:03:08` **Step 2.2** (layer 2): applied the quality gate to every raw record.
  `{"source": "app_store", "output": "data/verified/app_store/records.jsonl", "verified": 71, "rejects": "data/raw/rejected/app_store/rejected.jsonl", "rejected": 4, "rejected_by_reason": {"language: does not look like English": 1, "reviewed by hand: not the brand's own text": 3}}`
- `23:03:08` **Step 2.3** (layer 2): applied the quality gate to every raw record.
  `{"source": "rss_feed", "output": "data/verified/rss_feed/records.jsonl", "verified": 31, "rejects": "data/raw/rejected/rss_feed/rejected.jsonl", "rejected": 11, "rejected_by_reason": {"language: does not look like English": 3, "reviewed by hand: not the brand's own text": 6, "too short: under 20 words": 2}}`

### PHASE GATE 2 | Judgment type: IJ | FLAGGED

GIGO gate: does the data meet the quality standard? (2026-11-30T23:03:08)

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


**Run ended** 2026-11-30T23:03:08: stopped on request after gate 2 (--data-only). Model calls logged: 0 (`logs/model-calls.jsonl`).
