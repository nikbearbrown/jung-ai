# data/verified/

Only records that passed the quality gate. Built by `pipeline/run_recipe.py` on 30 November 2026 from the captures in `../raw/`. Counts: `verification-summary.json`.

```text
data/verified/
  home_page/   -- 77 records | collected 2026-11-30 | What a reference brand says on its own public page
  app_store/   -- 71 records | collected 2026-11-30 | How a reference brand describes its own app
  rss_feed/    -- 31 records | collected 2026-11-30 | How a reference brand describes its own podcast
  verification-summary.json
  README.md
```

| Subfolder | File | Verified records | Raw records | Rejected | Last update | Quality gate applied |
|---|---|---|---|---|---|---|
| `home_page/` | `records.jsonl` | 77 | 84 | 7 | Collected 2026-11-30. Gate re-run 2026-11-30. | The common gate below |
| `app_store/` | `records.jsonl` | 71 | 75 | 4 | Collected 2026-11-30. Gate re-run 2026-11-30. | The common gate, plus the seller name read by a person |
| `rss_feed/` | `records.jsonl` | 31 | 42 | 11 | Collected 2026-11-30. Gate re-run 2026-11-30. | The common gate, plus the publisher and description read by a person |
| **Total** | | **179** | **201** | **22** | | |

Every source holds more than the 25 verified records the brief asks for.

## Quality gate applied to every source

A record passes only if all of these hold:

1. It is not on the hand-review list (`../raw/manual-exclusions.json`).
2. It has text.
3. It names its brand, has a source URL, and has a fetch date that is a real `YYYY-MM-DD` date.
4. Its reference archetype is one of the 12.
5. Its text is 20 to 120 words.
6. Its text holds no cookie, JavaScript, privacy-policy or block-page wording.
7. Its text looks like English (mostly plain letters, and enough common English words).
8. No earlier record has the same text, after lower-casing and stripping punctuation.

The rules are imported from `../../../03-data-pipeline/scripts/clean.py`. They are not a second copy. After the gate, the run checked that the result is the same 179 records Assignment 3 produced. It is (`verification-summary.json`, `matches_assignment_3_clean_set: true`).

**Quality gate applied to `home_page/`:** rules 1 to 8. The collector had already read `robots.txt` and skipped any path it disallowed.

**Quality gate applied to `app_store/`:** rules 1 to 8. Rule 1 matters most here. The collector keeps an app only if the seller name matches the brand, and a name match is not proof. A person read all 75 seller names.

**Quality gate applied to `rss_feed/`:** rules 1 to 8. Again rule 1 matters most. A person read the publisher and description of all 42 shows.

## Records rejected and why

| Reason | `home_page` | `app_store` | `rss_feed` | Total |
|---|---|---|---|---|
| Reviewed by hand: not the brand's own text | 0 | 3 | 6 | 9 |
| Too short: under 20 words | 4 | 0 | 2 | 6 |
| Language: does not look like English | 1 | 1 | 3 | 5 |
| Empty: no copy could be read from the page | 2 | 0 | 0 | 2 |
| Duplicate text | 0 | 0 | 0 | 0 |
| **Rejected** | **7** | **4** | **11** | **22** |

Every rejected record is listed with its reason in `../raw/rejected/<source>/rejected.jsonl`.

## Fields in each record

`record_id`, `brand`, `archetype_reference`, `source`, `source_url`, `title`, `published_date`, `fetch_date`, `language`, `word_count`, `text`. The meanings are in `../../../03-data-pipeline/README.md`, Part 2.

## Read before using

- **One day.** Everything was collected on 30 November 2026, a sale weekend. Several home pages lead with offers.
- **"Verified" means it passed this gate.** It does not mean a person confirmed every publisher. The 9 exclusions came from reading names. The other apps and shows were not checked beyond the name and description.
- **The reference archetype is one strategist's reading of the brand as a whole** (Nina's board). It is a label to compare against, not the truth about a 100-word excerpt.
- **It is other people's text.** Short excerpts with their URLs. Whole pages are not stored.
- **No refresh schedule is set.** Collecting again sends requests to other people's sites and needs the owner's approval.
