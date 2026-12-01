# Assignment 3: Build Your Data Pipeline

**"Collect Data for Your Madison Agent". Worked with Jung AI as the project. 100 points maximum. Board sections follow the brief in order.**

## Summary

- An n8n workflow, `jung-ai-collect-copy`, ran on 30 November 2026 and collected real, public brand copy for the 96 reference brands on Nina's board, from three sources.
- It saved **179 clean records** out of 201 collected (89.1%), covering 93 of the 96 brands. Every record has the brand, the reference archetype, the source URL, the fetch date, the text and a word count. Counts are in `data/quality-report.json`.
- The data answers the gap named in the project documents: there was no set of real brand copy to test Jung AI against. Each text is a short excerpt (120 words at most), not a whole page.
- The demo video and the annotated screenshots are **NOT DONE: needs a person**. The demo script and shot list are written below.
- The reference archetype on each record is Nina's reading of the brand. It is a label to compare against, not the truth about the company.

Files in this folder:

| File | What it is |
|---|---|
| `README.md` | This document |
| `workflow/jung-ai-collect-copy.json` | The n8n workflow export (7 nodes). Importable. |
| `brands.csv` | The 96 brands from `../../docs/archetype-system.md`, each with its reference archetype, one page URL and the App Store search term |
| `scripts/collect.py` | Collects one source per call: `home_page`, `app_store` or `rss_feed`. Python standard library only. |
| `scripts/clean.py` | Checks, dedupes, saves the data set and writes the quality report |
| `data/brand_copy.jsonl`, `data/brand_copy.csv` | **The data set.** 179 clean records, the same rows in two formats. |
| `data/raw/` | What each source returned before cleaning (201 records) and `feeds_found.json` |
| `data/rejected.jsonl` | The 22 dropped records, each with its reason |
| `data/manual-exclusions.csv` | 9 records ruled out by reading them, each with its reason |
| `data/quality-report.json` | Every count quoted in this README |
| `logs/` | One log line per attempt for each source, a summary per source, and the two n8n run logs |
| `.gitignore` | Keeps the local n8n folder (`.n8n-local/`) out of the repository |

---

## The Big Picture: what data, and why

Jung AI reads a piece of brand copy and says which of the 12 archetypes it sounds like. To test that, it needs real copy from brands whose archetype a strategist has already named. Nina's board lists 96 example brands, eight per archetype. `../../docs/existing-material.md` says what was missing: "No labeled set of real brand copy to calibrate or test against." This pipeline builds the first version of that set.

### The brief's "Two Rules That Save You", applied

| Rule | How it was followed |
|---|---|
| Quality Over Quantity | 179 clean records. The brief's "Outstanding" range is 150 to 300. No attempt was made to collect more. |
| Collect Once, Reuse Forever | The workflow fetched once. `collect.py` now reuses the saved files and fetches nothing unless `JUNG_REFRESH=1` is set. The second n8n run (`logs/n8n-execute-rerun.log`) took 0.3 seconds because it reused the saved data. |

### "Where to Get Your Data": the three sources against the brief's list

| # | Source | Kind, in the brief's terms | Login or key | Why it is brand copy |
|---|---|---|---|---|
| 1 | Each brand's own public page | Not on the brief's list. Public pages, read only where the site's `robots.txt` allows it. | None | The brand wrote it for its own site |
| 2 | Apple's iTunes Search API | Not on the brief's list by name. A public API with no login, like the ones the brief lists under "Tier 1: RECOMMENDED". | None | The App Store description is written by the brand for its own app |
| 3 | RSS feeds | "RSS Feeds: No login needed", listed under "Tier 1: RECOMMENDED" | None | The show description in a brand's own podcast feed is written by the brand |

Nothing from the brief's "Tier 3: AVOID" list was used. Wikipedia was not used: an encyclopedia summary is not the brand's own voice.

**Polite reading.** The collector names itself as a generic client, uses no login, reads `robots.txt` first and skips any path it disallows, asks each brand site for one page, and saves a short excerpt and the URL instead of the page. One thing to be plain about: the home page source ran twice on 30 November 2026, once as a trial from the command line and once inside the n8n workflow, so each brand site received two page requests in total. The trial's output was overwritten by the n8n run.

---

## Part 1: Working Data Collection Workflow (40 points)

**"Build Your Data Pipeline"**

### The workflow

Name: `jung-ai-collect-copy`. File: `workflow/jung-ai-collect-copy.json`. Seven nodes, three node types.

```mermaid
flowchart LR
  S["Start<br/>Manual Trigger"] --> A["Source 1: brand home pages<br/>Execute Command"]
  A --> B["Source 2: App Store listings<br/>Execute Command"]
  B --> C["Source 3: brand RSS feeds<br/>Execute Command"]
  C --> D["Check sources<br/>Code"]
  D --> E["Clean, dedupe, save<br/>Execute Command"]
  E --> F["Run summary<br/>Code"]
  A -. "finds the feeds<br/>each page advertises" .-> C
```

| # | Node | Type | What it does |
|---|---|---|---|
| 1 | Start | Manual Trigger | Kicks off the run |
| 2 | Source 1: brand home pages | Execute Command | `python3 scripts/collect.py home_page`: `robots.txt`, then one page per brand |
| 3 | Source 2: App Store listings | Execute Command | `python3 scripts/collect.py app_store`: one search per brand, keeps the app only if the seller is the brand |
| 4 | Source 3: brand RSS feeds | Execute Command | `python3 scripts/collect.py rss_feed`: feeds found by node 2, plus each brand's own podcast feed |
| 5 | Check sources | Code | Reads each source's one-line summary. A source that failed is marked "Source unavailable" and the run goes on. |
| 6 | Clean, dedupe, save | Execute Command | `python3 scripts/clean.py`: checks, dedupes, writes the JSONL, the CSV and the quality report |
| 7 | Run summary | Code | One readable summary of the run |

**How the sources fit together.** All three are driven by the same file, `brands.csv`, so every record carries the same brand name and reference archetype. Source 3 depends on Source 1: the home page step writes down any feed a brand's page advertises (`data/raw/feeds_found.json`), and the feed step reads it.

### What ran, and what it returned

The workflow was run with `n8n execute --id jungAiCollectCopy01` against a local n8n folder (n8n 1.113.3). It started at 03:13:31 UTC on 1 December 2026 (22:13 on 30 November, local time) and finished at 03:25:32, about 12 minutes. Exit code 0. Full output: `logs/n8n-execute-run.log`.

| Source | Attempts | Got copy | Did not | What happened to the rest | Seconds |
|---|---|---|---|---|---|
| 1. Brand home pages | 96 brands | 84 | 12 | 8 sites answered 403 (blocked automated readers), 1 network error, 2 paths disallowed by `robots.txt`, 1 `robots.txt` unreadable so the site was skipped | 18.3 |
| 2. App Store listings | 96 searches | 75 | 21 | No app in the first 5 results whose seller matched the brand | 347.6 |
| 3. RSS feeds | 96 podcast lookups, then 52 feeds | 42 | 10 feeds | 46 brands had no show under their own name. Of 52 feeds: 7 were on hosts whose `robots.txt` could not be read, 1 path was disallowed, 2 had no items. | 355.3 |
| **Total** | | **201 raw records** | | | |

Numbers are from `logs/home_page.summary.json`, `logs/app_store.summary.json`, `logs/rss_feed.summary.json` and the per-attempt logs next to them. Sources 2 and 3 are slow on purpose: one call every 3.2 seconds, to stay under about 20 calls a minute to Apple's API.

**The workflow ran twice.** The first run collected everything and produced 185 clean records. I then read the publisher names and found 9 records that were not the brand's own text (see Part 3). I listed them in `data/manual-exclusions.csv` and ran the workflow again. The second run reused the saved data and re-ran the cleaning: 179 clean records (`logs/n8n-execute-rerun.log`). One more thing to be plain about: I added the exclusion-file support to `clean.py` while the first run was still collecting, before its cleaning step ran. The file did not exist yet, so the first run's result was not affected.

### What Your Workflow Needs: checked against the brief

| Requirement | Met? | Evidence |
|---|---|---|
| Collects data that addresses the Assignment 2 problem | Yes | Real brand copy with a strategist's archetype label, which is what the copy test needs |
| At least 3 different data sources | Yes | Home pages, App Store listings, RSS feeds. All three returned data. |
| Saves data in an organized format | Yes | `data/brand_copy.jsonl` and `data/brand_copy.csv`, 11 named fields |
| Runs on your computer and is repeatable | Yes | Ran twice with `n8n execute`. Steps are in the Setup Guide. |
| 50 to 300 clean, relevant records | Yes | 179 |

### Where this differs from the Assignment 2 plan

Assignment 2 said the workflow `jung-ai-copy-test` (the three agents) would be built in Week 3. This brief asks for data collection only: "Don't worry about analysis yet — that's Assignment 4." So this assignment builds a separate collection workflow, and `jung-ai-copy-test` is built and run in Assignment 4, on this data. The node types here are Manual Trigger, Execute Command and Code. Execute Command is on by default in n8n 1.113.3, so no setting was changed to enable it.

---

## Part 2: Data Documentation & Demo (24 points)

**"Prove Your Pipeline Works"**

### 1. Data Inventory (8 pts)

## Project: Jung AI

## Problem: Jung AI had no real brand copy to test against. This data is real, public copy from brands a strategist has already assigned to an archetype.

### Data Collected:

**Source 1: Brand home pages (each brand's own site)**
- Type: The page's description and its headline and paragraph text, cut to 120 words
- Amount: 84 records collected, 77 clean
- Purpose: The copy a brand puts in front of every visitor. The main input for the copy test.
- Collection method: `robots.txt` read first, then one GET per site with a generic client name. Text taken from the meta description, `h1` and `p` tags. Navigation, footers, forms and scripts skipped.
- Quality: 77/84 complete records

**Source 2: App Store listings (Apple iTunes Search API)**
- Type: The description of the brand's own app, cut to 120 words, with the app's last release date
- Amount: 75 records collected, 71 clean
- Purpose: A second piece of brand-written copy, for brands whose home page is blocked or thin
- Collection method: One search per brand through the public API, no key. The app is kept only if the seller name matches the brand.
- Quality: 71/75 complete records

**Source 3: RSS feeds (brand podcast feeds, and feeds a brand's page advertises)**
- Type: The show description from the brand's own podcast feed, cut to 120 words, with the feed's last date
- Amount: 42 records collected, 31 clean
- Purpose: A third voice: how the brand describes itself when it is telling stories, not selling
- Collection method: Apple's public podcast directory is asked for a show published under the brand's exact name. The feed URL it returns is fetched once, where the host's `robots.txt` allows.
- Quality: 31/42 complete records

### Statistics:
- Total records: 201
- Clean records: 179 (89.1% quality rate)
- Sources: 3
- Brands covered: 93 of 96 (no clean record for Diesel, Pixar and Liquid Death)
- Records per reference archetype: Innocent 12, Everyman 16, Hero 17, Rebel 10, Explorer 13, Sage 20, Magician 15, Lover 13, Jester 13, Caregiver 19, Creator 15, Ruler 16
- Words: 20 to 120 per record, median 103, 16,059 in total
- Ready for: Assignment 4 sends these texts through the three agents (Pattern Extractor, Archetype Scorer, Voice Coach) and compares the top archetype with the reference label. That comparison measures agreement with one strategist, not accuracy.

All figures: `data/quality-report.json`.

**The fields**

| Field | Meaning | Example |
|---|---|---|
| `record_id` | Unique id: brand, source, number | `aveeno--home_page--1` |
| `brand` | Brand name as written on Nina's board | `Aveeno` |
| `archetype_reference` | The archetype Nina's board gives this brand. A reference label, not truth. | `Innocent` |
| `source` | `home_page`, `app_store` or `rss_feed` | `home_page` |
| `source_url` | Where the text was read | `https://www.aveeno.com/` |
| `title` | Page title, app name or show name | `Skin Care & Hair Care For Healthy Results \| Aveeno®` |
| `published_date` | App release date or feed date, `YYYY-MM-DD`. Empty for home pages, which carry no date. | |
| `fetch_date` | The day it was read, `YYYY-MM-DD` | `2026-11-30` |
| `language` | `en` on every clean record | `en` |
| `word_count` | Words in `text` | `101` |
| `text` | The excerpt, 20 to 120 words | "Therapeutic solutions powered by nature's best ingredients…" |

### 2. Setup Guide (8 pts)

**What needs to be installed first**

| Tool | Version used here | Check |
|---|---|---|
| n8n | 1.113.3 | `n8n --version` |
| Python 3 | 3.14.6 (standard library only, nothing to `pip install`) | `python3 --version` |

**Passwords or access codes:** none. No source needs a login or a key.

**Step-by-step**

1. Open a terminal in this folder (`assignments/03-data-pipeline`).
2. Point n8n at a local folder so it does not touch any n8n data you already have, and tell the workflow where this folder is:
   ```bash
   export N8N_USER_FOLDER="$PWD/.n8n-local"
   export N8N_PORT=5699
   export N8N_LISTEN_ADDRESS=127.0.0.1
   export JUNG_A3_DIR="$PWD"
   ```
3. Import the workflow:
   ```bash
   n8n import:workflow --input=workflow/jung-ai-collect-copy.json
   ```
4. Run it:
   ```bash
   n8n execute --id jungAiCollectCopy01
   ```
   With the saved data in place this takes under a second, because nothing is fetched again.
5. To collect fresh data, add `export JUNG_REFRESH=1` before step 4. Allow about 12 minutes.
6. Open `data/brand_copy.csv` in a spreadsheet, and read `data/quality-report.json` for the counts.
7. To see the workflow on the canvas instead: run `n8n start` with the same four variables, open `http://127.0.0.1:5699`, create the local owner account n8n asks for, open `jung-ai-collect-copy` and press **Execute workflow**. This step was not done here, because it needs a person to create that account.

**Common errors and how to fix them**

| What you see | Seen here? | Why | Fix |
|---|---|---|---|
| `status 403` for a brand in `logs/home_page.log` | Yes, 8 sites | The site blocks automated readers | Nothing to fix. The brand is skipped and logged. Do not disguise the client to get around it. |
| `robots.txt could not be read ... site skipped` | Yes, 1 site and 7 feeds | The site would not serve its `robots.txt`, so the collector cannot know what is allowed | Nothing to fix. It is skipped on purpose. |
| A record whose app or show belongs to someone else | Yes, 9 records | A name match is not proof of who published it | Read the publisher names in `logs/app_store.log` and `data/raw/rss_feed.jsonl`. Add the wrong ones to `data/manual-exclusions.csv` and run the workflow again. |
| `Source unavailable` in the run summary | No | A source returned nothing (network down, API changed) | The other sources still run. Check that source's log, then run again. |
| `feeds_found.json missing` in `logs/rss_feed.log` | No | Source 3 ran before Source 1 ever had | Run the whole workflow, not one step |
| App Store calls start failing part way | No | More than about 20 calls a minute | The script already waits 3.2 seconds between calls and waits 30 seconds once on a 403 or 429 |

### 3. Demo (8 pts)

**NOT DONE: needs a person.** A video needs someone to record it. The screenshot walkthrough needs the n8n canvas open in a browser, which needs a local n8n owner account, and it needs a PDF, which this repository does not hold (markdown only). The script and shot list are ready.

**Option A: video script (3 minutes max)**

| Time | On screen | Say |
|---|---|---|
| 0:00 to 0:25 | The n8n canvas with all 7 nodes | "This is the Jung AI collection workflow. One start, three sources, a check, a clean-up step and a summary. It collects real brand copy for the 96 brands on our archetype board." |
| 0:25 to 0:50 | Click Source 1, then Source 2, then Source 3 | "Each source is one command. Home pages, read only where robots.txt allows. App Store listings from Apple's public search. And the brands' own podcast feeds." |
| 0:50 to 1:30 | Press Execute workflow. Nodes turn green. | "I'm running it on saved data, so it takes a second. A fresh run takes about twelve minutes, because it waits between calls." |
| 1:30 to 2:00 | Open the Check sources output | "Each source reports how many records it returned. If one fails, it says Source unavailable and the others still run." |
| 2:00 to 2:40 | Open `data/brand_copy.csv` in a spreadsheet | "One row per piece of copy. Brand, the reference archetype, the source, the URL, the date, the word count, the text." |
| 2:40 to 3:00 | Open `data/quality-report.json` | "201 collected, 179 clean, 89 percent. Every dropped record is listed with its reason." |

**Option B: screenshot shot list (5 to 8 annotated screenshots)**

| # | Screenshot | Caption | Arrow or highlight on |
|---|---|---|---|
| 1 | Full canvas, all 7 nodes | The whole workflow: three sources feed one clean-up step | The three source nodes |
| 2 | Source 1 node settings | One command per source. The folder comes from `JUNG_A3_DIR`. | The command field |
| 3 | Check sources node, code open | A failed source is reported, not fatal | The `Source unavailable` line |
| 4 | The canvas after a run, all nodes green | The run finished with no errors | The green ticks |
| 5 | Run summary output | Records per source and the clean count | `clean: 179` |
| 6 | `data/brand_copy.csv` in a spreadsheet | The data set: 179 rows, 11 columns | The `archetype_reference` and `source_url` columns |
| 7 | `data/quality-report.json` | Every count, and eight checks that all pass | `all_checks_pass: true` |
| 8 | `data/rejected.jsonl` | Every dropped record has a reason | The `reason` field |

---

## Part 3: Data Quality (16 points)

**"Clean Data = Usable Data"**

### Quality numbers

| | Count | Source |
|---|---|---|
| Records collected | 201 | `data/quality-report.json`, `raw_records` |
| Clean records | 179 | `clean_records` |
| Dropped | 22 | `rejected_records`, listed in `data/rejected.jsonl` |
| Quality rate | 89.1% | `quality_rate_percent` |

**Why the 22 were dropped**

| Reason | Count | What it caught |
|---|---|---|
| Reviewed by hand: not the brand's own text | 9 | See the table below |
| Too short: under 20 words | 6 | Pages that gave only a short description (Walmart, National Geographic, American Express, Liquid Death) and two short podcast descriptions |
| Language: does not look like English | 5 | French podcast feeds for Lonely Planet, Google and Dior, a Portuguese Lindt app, and the Adobe home page, where the text was template placeholders, not copy |
| Empty: no copy could be read | 2 | Diesel and Pixar: pages built by scripts, with no readable text |
| Duplicate text | 0 | No two records had the same text |

**The hand review.** A name match is not proof. I read the seller name of all 75 apps and the publisher and description of all 42 shows, and ruled out 9 (`data/manual-exclusions.csv`):

| Brand | Source | What it really was |
|---|---|---|
| MTV | App Store | A Lebanese station's app (seller MURR TELEVISION SAL-MTV) |
| TOMS | App Store | Tom's Drive In. "toms" matched inside "Tomsons". |
| Dr. Martens | App Store | Martens Events, by a person with that surname |
| Old Spice, Rolls-Royce, Four Seasons, IKEA, M&M's | RSS | Personal podcasts that use the brand's name |
| Victoria's Secret | RSS | Someone else's fragrance review |

The other shows were not checked beyond the name and a reading of the description. A publisher called "Walmart" in Apple's directory is very likely Walmart, but that is not verified.

### Quality Checklist

| The brief's check | Result | How it is checked |
|---|---|---|
| 80%+ of records are complete | 89.1% clean | `clean.py` counts it |
| Essential information present in every record | Pass | Brand, reference archetype, source, source URL, fetch date, text and word count are present in all 179. The brief's "title, date, source": title is present on every record, the fetch date on every record, and a published date on 102 (apps and feeds have one, home pages do not). |
| Duplicates removed | Pass | Text is compared after lower-casing and stripping punctuation. 0 duplicates were found. |
| Dates in a standard format | Pass | `fetch_date` and `published_date` are `YYYY-MM-DD` and are parsed as real dates |
| Data is relevant to your problem | Pass, with a limit | Every record is a brand's own text. See "What the data is like" below. |

### Checks built into the pipeline

Every check runs on every run. `clean.py` writes the result to `data/quality-report.json`, and all eight passed:

1. Every clean record has all essential fields
2. Every `fetch_date` is a valid `YYYY-MM-DD` date
3. Every `published_date` is empty or a valid `YYYY-MM-DD` date
4. `record_id` is unique
5. No two clean records share the same text
6. `word_count` matches the text
7. Every text is 20 to 120 words
8. Every `source_url` starts with `https://`

Before that, `collect.py` drops boilerplate blocks while reading a page: cookie notices, "enable JavaScript" messages, sign-in prompts, shipping banners, copyright lines. It dropped 33 such blocks across 19 home pages (`logs/home_page.log`, field `boilerplate_blocks_dropped`). `clean.py` checks again and found no boilerplate left in the 201 records.

### What the data is like (read before using it)

- **It was collected on 30 November 2026, a sale weekend.** Several home pages lead with Black Friday and Cyber Monday offers. That is real brand copy on that day, and it is not the brand at its most characteristic.
- **Home page text is a mix.** The excerpt joins the page description with the first paragraphs. It reads as fragments, not as one written piece.
- **App Store text describes features.** It tells you what the app does more than who the brand is.
- **One excerpt is not the brand.** The reference label describes the brand as a whole, across years of work. A 100-word excerpt of one page may honestly sound like something else.
- **It is other people's text.** Excerpts are short and each carries its URL. Whole pages are not stored.

---

## Excellence Points (20 points)

**"The Top Work Rises"**

These points are comparative, so they cannot be claimed here. What exists for each line:

| Line | What is in this folder |
|---|---|
| Data Quality & Care: clearly structured and easy to read (5) | 11 named fields, the same in JSONL and CSV, sorted by archetype then brand, with a field table above |
| Data Quality & Care: checks that catch mistakes (3) | Eight automatic checks, a boilerplate filter, a language check, and a hand review that found 9 wrong records |
| Data Quality & Care: quality numbers with enough detail (2) | Counts by source, by reason and by archetype, with every dropped record listed |
| Technical Craft: handles problems without crashing (3) | 12 home pages and 10 feeds failed or were skipped during the run and the workflow finished with exit code 0. A whole source failing is reported as "Source unavailable". That path is written and was not triggered in a real run. |
| Technical Craft: sources connected in a way that makes sense (2) | One brand list drives all three. The feed step uses what the home page step found. |
| Documentation & Presentation Design (5) | This README. The Figma board and PDF need a person. |

---

## Data Volume Standards

| Standard in the brief | This pipeline |
|---|---|
| Good enough: 50 to 100 records from 3 sources | |
| Strong: 100 to 200 records from 3 sources | **179 records from 3 sources** |
| Outstanding: 150 to 300 records from 3+ sources | 179 is inside this range. Whether the work is "outstanding" is the graders' call. |

---

## Latest project evidence (December 2026)

![Data collection and copy-scoring stages recorded in Assignments 3 and 4.](../../docs/architecture/05-tested-assignment-workflow.svg)

The saved [quality report](data/quality-report.json) records 179 clean excerpts across 93 brands: 77 home-page, 71 App Store and 31 RSS records. [Assignment 4](../04-scale-and-intelligence/) used this material in its local scoring runs. The excerpts and brand-level reference labels are exploratory; they are not an independently labeled ground truth set.

The proposed [company social intake](../../agents/company-social-archetype-audit/) is **a different path**, with approved organizational publishers, explicit post-level receipts and optional supplied media. Its [handoff diagram](../../docs/architecture/02-agent-handoffs.svg) is not evidence that this collection run downloaded social posts or images. Likewise the sample was not built as the [matched canon and category baseline](../../agents/brand-consistency-audit/) needed for style benchmarking. **Source reference:** [Nina’s strategy board (FigJam)](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System).

## Rubric self-check

| Rubric line | Status | Note |
|---|---|---|
| Part 1: Workflow runs without major errors (15) | Done | Two runs with `n8n execute`, exit code 0. Logs in `logs/`. |
| Part 1: Collects data relevant to your problem (15) | Done | Real brand copy with a reference archetype per record |
| Part 1: Saves data in a usable, organized format (10) | Done | JSONL and CSV, 11 fields |
| Part 1: at least 3 different sources | Done | Home pages 77, App Store 71, RSS 31 clean records |
| Part 1: 50 to 300 clean, relevant records | Done | 179 |
| Part 2: Data Inventory (8) | Done | In the brief's template, with real counts |
| Part 2: Setup Guide (8) | Partly | Steps 1 to 6 were run here. Step 7 (the canvas in a browser) was not, because it needs a local n8n account. |
| Part 2: Demo (8) | NOT DONE: needs a person | Video script and screenshot shot list are written |
| Part 3: Data is clean and organized consistently (8) | Done | Eight checks pass on all 179 records |
| Part 3: Quality numbers documented (8) | Done | 201 collected, 179 clean, 89.1%, with reasons for all 22 dropped |
| Excellence: Data Quality & Care (10) | Partly | The work is done. The points are comparative. |
| Excellence: Technical Craft (5) | Partly | Partial failures were handled in a real run. The whole-source failure path was not triggered. |
| Excellence: Documentation & Presentation Design (5) | Partly | README is done. Board and PDF need a person. |
| Submit: n8n Workflow Export, `LastName_FirstName_A3_Workflow.json` | Partly | The export is `workflow/jung-ai-collect-copy.json`. A student renames it with their own name. |
| Submit: Documentation PDF | NOT DONE: needs a person | This README holds the inventory, setup guide and quality numbers. Exporting it to PDF is left to the student. |
| Submit: Data File (CSV or JSON) | Done | `data/brand_copy.csv` and `data/brand_copy.jsonl` |
| Submit: Demo | NOT DONE: needs a person | See Part 2, section 3 |

### Sources read for this assignment

- The 96 brands and their reference archetypes: `../../docs/archetype-system.md` (Nina's board)
- Each brand's page: the URL is in `brands.csv`, and the URL actually read is on each record
- Apple iTunes Search API, `https://itunes.apple.com/search` (software and podcast searches), read 30 November 2026
- Podcast feed URLs: on each `rss_feed` record in `data/raw/rss_feed.jsonl` (`feed_url`)
