# Recipe file: Jung AI

The recipe below follows the template in the Assignment 6B brief, line for line. It is kept in one plain-text block so the layout stays exact. `pipeline/run_recipe.py` runs it. `brand_config.json` holds the same gates in machine-readable form. A student submitting this renames the file `recipe_[LastName].md`.

```text
RECIPE: Jung AI copy test
Version: 1.0 | Last run: 2026-11-30 | Run frequency: On demand

--- EXECUTIVE SUMMARY ---
Jung AI helps brand managers see which of 12 brand archetypes a piece of their
copy sounds like, with the quoted phrases behind the answer, so they can catch
copy that has drifted from the voice they chose before it goes out. This recipe
takes real brand copy from three public sources, keeps only the records that
pass a written quality gate, reads a small batch of them three times each
against all 12 archetypes, and writes one report a brand manager can read.
A conductor runs it on demand: Claude Code, a colleague, or the owner, with
`python3 pipeline/run_recipe.py`. A successful run produces verified data in
data/verified/, a run log with the decision at every gate, and one report in
logs/reports/ that shows each label, the whole blend, the quoted phrases and
how steady the three readings were. A result is evidence, not a verdict.

--- GATE 0: BEFORE THE RUN ---
PHASE GATE 0 | Judgment type: [PA]
  Good looks like: The owner has approved this run: which data, how many
                   records (4), how many model calls (28 planned, 34 at most),
                   and that nothing is fetched, published or sent.
  Bad looks like:  The run would fetch from outside sites, spend more model
                   calls than the budget, or send results anywhere, with no
                   recorded approval.
  Response:        Hard stop. The run does not start.
  Test:            run_recipe.py checks the planned calls against the budget
                   and that run_settings.fetch_fresh_data is false.

--- LAYER 1: EXTERNAL SOURCES → data/raw/ ---
Step 1.1 Brand home pages
  Action: Copy the saved capture of each reference brand's own public page
          (description, headline and first paragraphs, 120 words at most).
          Collected 2026-11-30 by the Assignment 3 workflow, which read
          robots.txt first and asked each site for one page.
          This recipe does NOT fetch again.
  Output: data/raw/home_page/home_page-as-received-2026-11-30.jsonl
  TODO: APPROVE  A fresh fetch sends requests to 96 brand sites. It needs the
                 owner's yes each time. RESOLVED for this run: not fetched.

Step 1.2 App Store listings (Apple iTunes Search API)
  Action: Copy the saved capture of each brand's own app description, found
          through Apple's public search API (no key, no login).
  Output: data/raw/app_store/app_store-as-received-2026-11-30.jsonl
  TODO: DATA SOURCE  RESOLVED: wired up in Assignment 3
                     (03-data-pipeline/scripts/collect.py app_store).

Step 1.3 RSS feeds (brand podcast feeds)
  Action: Copy the saved capture of each brand's own podcast show description.
  Output: data/raw/rss_feed/rss_feed-as-received-2026-11-30.jsonl
  TODO: DATA SOURCE  RESOLVED: wired up in Assignment 3
                     (03-data-pipeline/scripts/collect.py rss_feed).

Step 1.4 Hand-review list
  Action: Copy the list of records a person ruled out by reading seller and
          publisher names (9 records).
  Output: data/raw/manual-exclusions.json
  TODO: APPROVE  A person must read the seller and publisher names again
                 whenever new app or podcast records arrive.

PHASE GATE 1 | Judgment type: [IJ]
  Good looks like: All three source files are present and parse. Each holds at
                   least 25 records as received (last run: 84, 75, 42). Every
                   record names its brand, its source URL and its fetch date.
  Bad looks like:  A source file is missing, empty or far smaller than last
                   time (a blocked site, a changed API), or records arrive with
                   no URL or date, so nobody can check where the text came from.
  Response:        Hard stop.
  Test:            Record counts per file, and the three fields on every record.

--- LAYER 2: data/raw/ → data/verified/ ---
Step 2.1 Quality gate, one source at a time
  Action: For every raw record: tidy the spaces and count the words, then
          reject it if it is on the hand-review list; has no text; has no
          brand, source URL or valid fetch date; has a reference archetype
          that is not one of the 12; has under 20 or over 120 words; holds
          cookie, JavaScript or block-page wording; does not look like
          English; or repeats another record's text. The rules are imported
          from 03-data-pipeline/scripts/clean.py.
  Output: data/verified/home_page/records.jsonl
          data/verified/app_store/records.jsonl
          data/verified/rss_feed/records.jsonl
          data/verified/verification-summary.json
  Rejects: data/raw/rejected/home_page/rejected.jsonl
           data/raw/rejected/app_store/rejected.jsonl
           data/raw/rejected/rss_feed/rejected.jsonl   with reason logged
  TODO: DEFINE  The line "flag a source that loses more than 30% of its
                records" is a starting value. Nobody has tuned it.

PHASE GATE 2 | Judgment type: [IJ]
  Good looks like: Every verified record passes the quality gate. Each source
                   keeps at least 25 verified records (last run: 77, 71, 31).
                   No two records share a text. Every rejected record is
                   listed with its reason.
  Bad looks like:  Text that is not the brand's own voice gets through: a
                   cookie notice, a block page, another language, or an app or
                   podcast that only shares the brand's name. Or one source
                   loses more than 30% of its records.
  Response:        Hard stop if a source falls under 25 verified records or a
                   check fails. Flag for review if a source loses more than
                   30%, and every time new data arrives.
  Test:            Seven automatic checks, listed in the run log.

--- LAYER 3: TOOL / AI PROCESSING ---
Step 3.0 Pick the records to read
  Action: With a fixed seed (7375), pick 2 home page records, 1 App Store
          record and 1 RSS record of 40 words or more, each from a different
          brand and a different reference archetype. Replace the brand's name
          in the copy with [brand].
  Output: The pick is written to the run log.
  TODO: DEFINE  Four records is the size this run's model-call budget allowed.
                The size of a normal batch has not been set.

Step 3.1 Three readings (Pattern Extractor, then Archetype Scorer, three times)
  Action: The Pattern Extractor quotes 3 to 8 phrases from the copy that
          signal an archetype. Code drops any phrase that is not in the copy
          word for word. The Archetype Scorer gives twelve scores from 0 to
          100. This happens three times for the same text.
  Model:  claude-haiku-5-5 through Claude Code headless (claude -p), no API
          key. The project is model-neutral: the prompts and the reference
          data are the product, and the model can be swapped. Prompts:
          04-scale-and-intelligence/pipeline/prompts/ (used as they are).
  Output: Held in memory, then saved in step 3.3.

Step 3.2 Combine by rule (no model)
  Action: Take the middle score of the three for each archetype. Apply the
          fixed label rule to those twelve numbers (50 or more to lead, a
          15-point lead to be Single). Keep a phrase as evidence when at least
          two readings quoted it. Record the lowest and highest score for
          each archetype, and each reading's own top archetype and label.
  Model:  None. Plain code: 06a-wrap-your-tool/app/engine.py and the rule
          functions in 04-scale-and-intelligence/pipeline/jung.py.
  Output: Held in memory, then saved in step 3.3.
  TODO: DEFINE  The label thresholds (50 and 15) are starting rules from
                Assignment 2. They are not calibrated against strategists.

Step 3.3 Voice Coach
  Action: Compare the combined result with the intended archetype and point to
          the evidence phrases that pull away from it, with a reason each. It
          does not rewrite. In this recipe the "intended" archetype is the
          reference label from Nina's board, because the brands' own stated
          intent is not known.
  Model:  claude-haiku-5-5 through Claude Code headless, one call per record.
  Output: logs/handoffs/[record_id].json   the full result for one record
          logs/model-calls.jsonl           one line per model call

PHASE GATE 3 | Judgment type: [TO]
  Good looks like: All three readings finish. Every quoted phrase is in the
                   copy word for word. There are twelve whole-number scores
                   from 0 to 100. The result passes the independent contract
                   check. The three readings agree on the top archetype and
                   the label.
  Bad looks like:  The readings disagree on the top archetype or the label
                   (in the Assignment 4 test the label held on three runs for
                   only 5 of 12 texts). A phrase is quoted that is not in the
                   copy. One archetype tops most of a batch (Creator topped 9
                   of 37 brands; Rebel and Innocent topped none).
  Response:        Flag for review when readings disagree: the result goes
                   into the report marked "Not steady", as a leaning, with the
                   range of every score. Hard stop if a record does not finish
                   or fails the contract check. Log and continue for a single
                   dropped phrase.
  Test:            Four automatic checks, plus a count of top archetypes
                   across the batch for a person to look at.
  TODO: DEFINE  How lopsided a batch may be before a person must look.

--- LAYER 4: logs/reports/ → USER ---
Step 4.1 Write the report
  Action: Write one markdown report for the batch and one wheel picture per
          record. Reader: a brand manager or strategist. Decision it supports:
          which pieces of copy to read again before they go out, and which
          lines to look at first. Sections: what this is; summary table
          (brand, source, label, top and second with ranges, steady or not,
          reference archetype, match, lines flagged); then per record: label
          and reason, steady or not, the three readings, the copy and its
          source, the whole blend, the quoted phrases, the lines pulling away;
          then how to read the report.
          Delivery: a file on disk. Nothing is sent, posted or published.
  Output: logs/reports/jung-ai-copy-test-report-[DATE].md
          logs/reports/[record]-wheel.svg
          logs/run-log.md and logs/run-log.jsonl
          logs/reports-listing.md
  TODO: REPORT FIELD  The column "Reference archetype" needs a label a brand
                      team will not misread as "the right answer". Today a
                      note above the table explains it.
  TODO: APPROVE  A person reads the report before it goes to any brand team.

PHASE GATE 4 | Judgment type: [TO]
  Good looks like: A brand manager can read the label, the top two, the whole
                   blend and the quoted phrases without help, can see how
                   steady the reading was, and can tell which lines to look at
                   again. Every number equals the saved result.
  Bad looks like:  A label shown without its spread. A Confused result
                   softened. Wording that judges a person or a company and not
                   the writing. A reference label presented as the truth
                   about a brand.
  Response:        Flag for review: a person reads the report first. Hard stop
                   on sending until they have.
  Test:            Four automatic checks on the report file. The reading
                   itself needs a person.

--- AT ANY STEP ---
PIPELINE FAILURE | Judgment type: [PF]
  Good looks like: A failed model call is retried once. The log names the step
                   and the reason. Nothing half-finished is written to
                   data/verified/ or logs/reports/.
  Bad looks like:  The model cannot be reached, the call budget is used up, or
                   a step crashes, and the run would carry on with results
                   missing.
  Response:        Hard stop. The human decides: run again, run fewer records,
                   or wait.

EXCEPTION | Judgment type: [EI]
  Good looks like: Edge cases are named in the log and left for a person: copy
                   that is not brand copy, another language, a personal text,
                   a brand whose reference label is disputed.
  Bad looks like:  The recipe guesses. It scores a legal notice as if it were
                   brand voice, or treats one strategist's label for a brand
                   as a fact about a 100-word excerpt.
  Response:        Flag for review.

--- CONDUCTOR NOTE ---
The data was collected on one sale weekend, 30 November 2026. Several home
pages led with offers that day and not with the brand's usual voice. Expect
low scores and Confused labels on those records, and do not read them as the
brand losing its archetype. More widely: a label from this tool moves when the
same text is read again. Three readings show that movement. They do not remove
it, and nobody has yet measured whether the middle of three readings is itself
stable. If the three readings name three different archetypes, the right
conclusion is "this text does not lean clearly", not whichever name landed in
the middle. And the reference label on each record is one strategist's reading
of the whole brand. When the tool and the label differ, the data cannot say
who is right.

--- OPEN TODOs ---
  TODO: DATA SOURCE   Labels from several strategists on the same excerpts.
                      Blocking: needs people. Until it exists, agreement can
                      only be measured against one person's brand-level labels.
  TODO: DATA SOURCE   A refresh schedule for the three sources. Blocking: the
                      owner has not decided whether or how often to re-collect.
  TODO: DEFINE        The label thresholds (50 and 15). Blocking: needs the
                      strategist labels above.
  TODO: DEFINE        A steadiness target. Assignment 2 proposed 9 of 10 over
                      five runs. Not met, not re-set. Blocking: owner decision.
  TODO: DEFINE        How lopsided a batch may be (one archetype on top) before
                      a person must look. Blocking: no decision yet.
  TODO: DEFINE        Whether a weak result reads "Confused" or "insufficient
                      evidence". The agents/ folder proposes the second. It
                      would have changed 11 of the 16 Confused results in the
                      Assignment 4 first runs. Blocking: Nina and Nik Bear
                      Brown decide.
  TODO: DEFINE        The 30% reject line at gate 2 and the batch size.
                      Blocking: no tuning data yet.
  TODO: DEV           Measure whether the middle of three readings is stable:
                      repeat sets of three on a fixed set of texts. Blocking:
                      model-call budget. About 6 calls per set per text.
  TODO: DEV           A fresh-fetch mode for layer 1 inside this recipe. Today
                      a fresh fetch means running the Assignment 3 workflow.
  TODO: APPROVE       Any fresh fetch from the 96 brand sites and Apple's API.
  TODO: APPROVE       A person's sign-off at gates 1 to 4. In the 2026-11-30
                      run the conductor went on from the automatic checks
                      alone. Human sign-off was given only at gate 0.
  TODO: APPROVE       Sending any report to a brand team.
  TODO: REPORT FIELD  A user-facing name for the "Reference archetype" column.
  TODO: REPORT FIELD  A user-facing name for "Not steady". It has not been
                      shown to a real reader.
```

## Notes on the format

- The template's four layers, executive summary, typed phase gates, conductor note and open TODOs are all present, in the template's order. Three things were added: Gate 0 (PA) before layer 1, a "Test" line under each gate, and the two "at any step" entries (PF and EI), so that all five judgment types have a place.
- The recipes folder the brief points to (github.com/nikbearbrown/madison, `recipes/`) was read on 30 November 2026. It has no `README.md`. The standardization rules are in `recipes/cowork_recipe_standardize.md`. Three of its rules were applied here: every TODO has one of the five types, every gate has a specific test instead of "review output", and the report step names its sections, its reader and the decision it supports. Its section layout (Purpose, Inputs, Output Contract, Snickerdoodle commands) differs from this brief's template. The brief's template was followed, since the brief is the assignment.
