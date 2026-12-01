# Trademark search log

**This is not legal clearance.** It is a first look at one public database, on one day, by one
searcher who is not a lawyer. A trademark attorney must review any name before it is filed or
relied on. The product requirements already list that review as an open risk.

- **Date:** 30 November 2026 (evening, US Eastern)
- **Database:** USPTO Trademark Search, <https://tmsearch.uspto.gov/search/search-information>
- **How:** typed into the site's own search box in a browser. No account, no saved search.
- **Status filter:** left at the default, which shows live and dead records together.
- **Justia:** the brief names <https://trademarks.justia.com>. A request to
  `https://trademarks.justia.com/search?q=jungai` returned HTTP 403 with a "Just a moment..."
  bot-check page. The bot check was not worked around. **Justia: not checked.**
- **Screenshots:** none were saved. The brief asks for them. A person needs to repeat the queries
  below and capture the screens.

## What each search type does

- **Wordmark** (the default): finds marks that contain the typed word as a whole word. Typing two
  words, with or without quotation marks, returned every mark with either word (12,385 and 12,632
  results for `jung ai`), so two-word names cannot be checked this way.
- **Field tag:** `CM:word1 AND CM:word2` finds marks that contain both words. Checked against a
  known case first: `CM:archetype AND CM:ai` returned exactly one record, ARCHETYPE AI, so the
  syntax works.

## Queries and results

| # | Query (exactly as typed) | Search type | Result |
|---|---|---|---|
| 1 | `jungai` | Wordmark | No results found |
| 2 | `CM:jung AND CM:ai` | Field tag | No results found |
| 3 | `jung` | Wordmark | 278 results (the status filter counted 135 live, 143 dead). Only the first page was read. See notes below. |
| 4 | `archetypecheck` | Wordmark | No results found |
| 5 | `CM:archetype AND CM:check` | Field tag | No results found |
| 6 | `archetypemeter` | Wordmark | No results found |
| 7 | `CM:archetype AND CM:meter` | Field tag | No results found |
| 8 | `archetypescore` | Wordmark | No results found |
| 9 | `archetypemonitor` | Wordmark | No results found |
| 10 | `CM:archetype AND CM:monitor` | Field tag | No results found |
| 11 | `copyarchetype` | Wordmark | No results found |
| 12 | `twelvefold` | Wordmark | 2 results, both dead: TWELVEFOLD MEDIA (serial 85463034, class 035, cancelled) and TWELVEFOLD TOUCH (serial 86177568, classes 035 and 042, cancelled), both Twelvefold Media Inc. |
| 13 | `soundslike` | Wordmark | 1 result, dead: SOUNDSLIKE (serial 77180152, class 016, crossword puzzles, abandoned 2008) |
| 14 | `twelvespoke` | Wordmark | No results found |
| 15 | `CM:twelve AND CM:spoke` | Field tag | No results found |
| 16 | `mythoscope` | Wordmark | 3 results: MYTHOSCOPE, **live, pending** (serial 99161247, class 009, downloadable interactive game software, Blue Dot Technology); MYTHOSCOPE, dead, abandoned (serial 99647974, class 041, HPLHS Inc); MYTHOSCOPE, dead, cancelled (serial 85152161, class 041, HPLHS, Inc.) |
| 17 | `archetype` | Wordmark | 202 results. Only the first page was read. It includes ARCHETYPE AI, **live, pending** (serial 98073226, classes 009 and 042, software using AI to analyze physical sensors, Archetype AI, Inc.) |
| 18 | `brandmythos` | Wordmark | No results found (checked because Jung AI is planned as a module of BrandMythos.ai) |

## Notes on query 3 (`jung`)

Records read on the first page that matter for "Jung AI":

| Mark | Status | Serial | Classes | Owner | Goods and services line as shown |
|---|---|---|---|---|---|
| C.G. JUNG | Live, registered | 79413086 | 035, 045 | Stiftung der Werke von C.G. Jung (Switzerland) | "IC 035: Business management and business administration, including..." (the line was cut off on screen; the full list was not opened) |
| JUNG | Live, registered | 79206518 | 009, 011, 037 | Albrecht Jung GmbH & Co. KG (Germany) | "IC 009: Electric connectors, in particular electric connection..." (cut off) |
| JUNG | Live, registered | 77420051 | 007, 012, 020 | JUNG Hebe- und Transporttechnik GmbH (Germany) | Lifting devices |
| JUNG | Live, registered | 78792838 | 044 | Mark R. Jung D.D.S., P.C. (North Dakota) | Dentistry services |
| DR. JUNG | Live, pending | 50079978 | 005, 030 | Angel Yeast (Hongkong) Co., Limited | Medicated sweets |

The other 270 or so records were **not read**.

## Not checked

- Justia (blocked, see above).
- Two-word forms of `archetype score`, `copy archetype` and `sounds like`.
- Sound-alike and look-alike spellings (for example "Young AI", "Yung AI", "Jungian").
- Design marks (logos) that look like a 12-spoke wheel.
- The full goods and services lists of the records above.
- State trademark registers, common-law (unregistered) use, app stores, company registers.
- Any register outside the United States (WIPO, EUIPO, Switzerland, Germany).
