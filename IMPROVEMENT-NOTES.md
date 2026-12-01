# Improvement notes for Jung AI

Written 30 November 2026 (America/New_York). These notes review the
[jung-ai](https://github.com/nikbearbrown/jung-ai) repository as it stood
on `main` at commit `5fcebe1` ("Organize Jung AI visualization options into a
gallery"). They are a design and research roadmap, not a change to the product,
prompts, or data. The originals in this repo were left untouched.

**What this project is.** Jung AI scores brand (and personal-brand) copy
against the twelve Mark and Pearson brand archetypes. It is not a dream
interpreter, a personality test, or a clinical Jungian analysis tool. Several
sections below discuss classical Jungian sources (Jung's texts, DreamBank,
ARAS, folklore corpora) because they can enrich the *rubric* or support a later
module. They are not a substitute for the brand-copy problem the repo already
solves, and they should not be treated as operational training data for the
current scorer without a clear, separate research design.

---

## 1. Current state

### 1.1 What exists

The repo is a substantial strategy-plus-prototype record, not an empty sketch.
As of this review it held several hundred files: product documents transcribed
from Nina's FigJam and Figma boards, a three-agent scoring pipeline that has
been run, a cleaned corpus of public brand copy, visualization prototypes, a
local web interface, and worked INFO 7375 assignments.

| Area | What is in the repo | Where |
|---|---|---|
| Product definition | Scores all 12 archetypes; returns top two, confidence, and a Single / Mixed / Confused label; optional comparison with an intended archetype; personal vs organizational tracks | [README.md](README.md), [docs/product-requirements.md](docs/product-requirements.md), [docs/archetype-system.md](docs/archetype-system.md) |
| Scoring pipeline | Pattern Extractor → Archetype Scorer → fixed label rule → Voice Coach (flags only; does not rewrite). Contract v1.0. Runnable via n8n or `python3 pipeline/jung.py run` | [assignments/04-scale-and-intelligence/pipeline/jung.py](assignments/04-scale-and-intelligence/pipeline/jung.py), [prompts/](assignments/04-scale-and-intelligence/pipeline/prompts/), [workflow/workflow_v2.json](assignments/04-scale-and-intelligence/workflow/workflow_v2.json) |
| Measured runs | 61 requests on 30 November 2026, all contract-PASS; 140 real calls to `claude-haiku-5-5` through Claude Code headless; 12 readable reports with wheels drawn from real scores | [assignments/04-scale-and-intelligence/README.md](assignments/04-scale-and-intelligence/README.md), [runs/analysis.json](assignments/04-scale-and-intelligence/runs/analysis.json), [outputs/](assignments/04-scale-and-intelligence/outputs/) |
| Brand-copy corpus | 179 clean records from 93 of 96 reference brands, from home pages, App Store listings, and RSS/podcast feeds, each capped at 120 words | [assignments/03-data-pipeline/](assignments/03-data-pipeline/), [data/quality-report.json](assignments/03-data-pipeline/data/quality-report.json) |
| Local interface | Paste / Analyzing / Result page that reads each text three times and reports the spread; localhost only | [assignments/06a-wrap-your-tool/](assignments/06a-wrap-your-tool/) |
| Visualizations | Thirteen illustrative SVG views plus a Nike/NASA evidence pilot (36 coded passages, one annotator) | [visualizations/](visualizations/), [docs/visualizations.md](docs/visualizations.md), [visualizations/archetype-evidence/](visualizations/archetype-evidence/) |
| Expert reference data | 177 brand-to-archetype assignments transcribed from 12 published wheels (105 brands); four-group mappings from ten of those wheels | [research/expert-mappings/](research/expert-mappings/) |
| Proposed, not built | Company social archetype audit; corpus-grounded brand consistency as a second axis; v2 public web app; Find your archetype quiz; image / visual-identity / video phases | [agents/](agents/), [docs/consistency-second-axis.md](docs/consistency-second-axis.md), [docs/wireframes.md](docs/wireframes.md) |
| Honesty about limits | The repo already records that labels move between runs, that agreement with Nina's brand-level labels is not accuracy, that thresholds are uncalibrated, and that results describe writing, not people | [README.md](README.md) (open questions), [assignments/04-scale-and-intelligence/README.md](assignments/04-scale-and-intelligence/README.md) Part 3 |

The assignment-4 quality numbers, which any improvement plan has to beat, are
already measured and saved:

- Top archetype matched Nina's *brand-level* reference label for **15 of 37**
  brands (40.5%). The reference was in the top two for 18 of 37 (48.6%).
- On 12 texts run three times: **8 of 12** kept the same top archetype; **5 of
  12** kept the same Single / Mixed / Confused label; **4 of 12** kept both.
  The median largest swing in any one archetype's score was **22.5 points**;
  the largest was **42**.
- The proposed Assignment 2 target was the same top archetype *and* label in
  **9 of 10** pieces across **five** runs
  ([assignments/02-project-plan/README.md](assignments/02-project-plan/README.md)).
  That target is not met.
- The tool put **Creator** on top for 9 of 37 brands and **Explorer** for 6.
  It never put **Rebel** or **Innocent** on top in that first-run set.
  Explorer, Sage and Creator reference brands matched 3/3; Innocent, Rebel and
  Magician matched 0/3.
- Evidence hygiene is already strong: 307 quoted phrases were kept because they
  appeared word for word in the copy; 2 were dropped. 0 malformed replies in
  140 real calls.

### 1.2 What is missing or unfinished

These gaps are already named in the repo. They remain the right ones.

1. **No trait table, lexicon, or "sounds like / doesn't sound like" lines for
   all 12 archetypes.** Only the Ruler has a full desire / fear / strategy /
   trap profile, in the Fellows' film notes summarized in
   [docs/existing-material.md](docs/existing-material.md). The scoring prompts
   currently inject only a name, core motivation, and motto
   ([pipeline/prompts/_archetypes.md](assignments/04-scale-and-intelligence/pipeline/prompts/_archetypes.md)).
2. **The four motivation groups are used in the wireframes and in several
   SVGs, but [docs/archetype-system.md](docs/archetype-system.md) still says
   the board does not assign archetypes to them.** The transcribed wheels
   almost all use the same four sets of three, which the expert-mappings
   README already flags as the likely intended grouping
   ([research/expert-mappings/README.md](research/expert-mappings/README.md)).
   That decision is still not written into the system document or the prompts.
3. **Shadow drift is not detected.** [docs/existing-material.md](docs/existing-material.md)
   and the Assignment 2 edge-case table already distinguish a shadow (the
   brand's own commitments curdling) from a category error (trying to become a
   different archetype). Mixed and Confused catch the second kind only.
4. **No gold labels on the same excerpts the model scores.** Agreement is
   currently measured against a strategist's label for the *brand*, not for the
   120-word excerpt. The Assignment 4 write-up already says this is the next
   measurement.
5. **No cross-model comparison.** Every scored run uses `claude-haiku-5-5`.
   The product claims to be model-neutral
   ([docs/product-requirements.md](docs/product-requirements.md)); that claim
   is untested.
6. **The median-of-three procedure in
   [assignments/06a-wrap-your-tool/app/engine.py](assignments/06a-wrap-your-tool/app/engine.py)
   has not itself been measured for stability.** The file says so.
7. **`research/brand-breakdowns/` is referenced** from
   [research/expert-mappings/README.md](research/expert-mappings/README.md)
   ("Whether any of these assignments hold up against the brands' own text is
   tested in `../brand-breakdowns/`") **but that folder is not in the repo.**
8. **The reported v1 Slack webhook is not checked in** under
   [agents/pasted-copy-scorer/](agents/pasted-copy-scorer/). The built, tested
   pipeline is the Assignment 4 workflow. Those two accounts should be
   reconciled in the top-level README so a new reader knows which path is
   real.
9. **v2 UI, quiz, public host, user testing, and human gate sign-off** are
   still marked "needs a person."
10. **No license, no root Python package, no CI, and no tests of scoring
    quality** — only structural error-handling tests with a fake model
    ([assignments/04-scale-and-intelligence/tests/](assignments/04-scale-and-intelligence/tests/)).
11. **Label thresholds, the 20-word floor, and the 5,000-character cap** are
    still the Assignment 2 starting guesses
    (`LEAD_FLOOR = 50`, `GAP = 15`, `MIN_WORDS = 20`, `MAX_CHARS = 5000` in
    [jung.py](assignments/04-scale-and-intelligence/pipeline/jung.py)).
12. **Copy is one of five inputs** in the Branding and AI chapter 5 procedure
    (tagline, visual language, what the brand refuses, how it treats the
    customer, what it does when things go wrong). The copy test reads only
    text, and the result screens do not yet say that as clearly as
    [docs/existing-material.md](docs/existing-material.md) recommends.

Nothing in the repo looks like private journals, therapy notes, or personal
résumés. The saved copy is public brand text, App Store descriptions, and
podcast-feed blurbs, plus the pasted examples used to exercise the local app.

---

## 2. Improvements to the analysis

### 2.1 Method rigor, starting from what was already measured

The highest-leverage work is not a new taxonomy. It is making the existing
twelve-score reading stable, calibrated, and honest about what the numbers
mean.

**Treat excerpt-level labels as the evaluation unit.** Nina's board labels in
[docs/archetype-system.md](docs/archetype-system.md) are useful priors, not
ground truth for a 120-word home-page or App Store excerpt. Sale-weekend and
feature-list pages already fooled the tool (Harley-Davidson's sale page came
out Confused, with Creator and Explorer on top; several Magician-reference
brands came out Creator). Have strategists label the *same excerpts* the
pipeline scored, blinded to the tool and to the brand-level reference. Keep
the board labels as a separate "expected brand personality" field.

**Split the Confused label.** Of the 37 first runs, 11 were Confused because
the top score was under 50, and 5 were Confused because three archetypes were
bunched above 50
([runs/analysis.json](assignments/04-scale-and-intelligence/runs/analysis.json),
`threshold_facts_first_runs`). Those are different situations. A reader
should see "too little signal" versus "several voices, none in front." The
company-audit design already reserves Confused for competing evidence and
uses "insufficient evidence" for a weak sample
([agents/company-social-archetype-audit/README.md](agents/company-social-archetype-audit/README.md)).
The pasted-copy scorer should do the same.

**Recalibrate the 15-point gap, or stop using a hard gap on a single run.**
A third of first runs sat within 5 points of the 15-point line, and scores
can move 20 points between runs. That is enough to explain why 7 of 12
repeated texts changed label. Options, in order of cost:

1. Show the Single / Mixed / Confused call as a *provisional* reading and
   always display the score ranges, as the 06a interface already begins to do.
2. Apply the rule to the median of *k* readings (k = 3 is already coded) and
   then *measure* whether that median is stable across a second trio. Do not
   assume it is.
3. Only emit Single when the lead is large relative to the observed
   run-to-run swing (for example, lead ≥ the median swing of 22.5, or ≥ a
   fitted standard deviation on a fixed probe set). Keep the current 50 / 15
   rule as a documented baseline for comparison, not as a silent default
   forever.

**Fix the Creator (and "build / design / create") pull.** The Assignment 4
write-up already suspects the prompt rewards those words. Add
counterexamples to the scorer and extractor: product-feature lists, "create
an account," "design your plan," and maker language that is ordinary SaaS,
not the Creator archetype. Add a short "does not count" list for each
archetype, not only a motto.

**Fix the missing Rebel and Innocent tops.** Those two went 0 for 3 against
the reference set, and Rebel is also the thinnest slice of the corpus (10
clean records, 6 of 8 brands — see
[data/quality-report.json](assignments/03-data-pipeline/data/quality-report.json)).
That may be a prompt problem, a data problem (sale pages, missing brands), or
both. Diagnose it on excerpt-level labels before changing the taxonomy.

**Stop scoring 120-word snippets as if they were the brand.** The collector
rightly caps excerpts, but the Nike/NASA pilot already showed that genre
(campaign vs design; mission vs science findings) moves the mix more than
year does
([visualizations/archetype-evidence/README.md](visualizations/archetype-evidence/README.md)).
The next corpus should keep channel, genre, and date, and should allow
longer, complete documents (still with a product cap for the paste box).
Compare like with like, as the consistency notes already argue.

**Keep independent scores and passage shares separate.**
[docs/visualizations.md](docs/visualizations.md) is right: do not normalize
the twelve 0–100 alignment scores into percentages and call them prevalence.
If a composition bar is shown, it must be built from passage-level codes with
a visible denominator, as the Nike/NASA pilot does.

**Name-masking is necessary and not sufficient.** Assignment 4 and 06a
already replace the brand or personal name with `[brand]` or `[name]`. Famous
taglines, product names, and "Just Do It" will still leak identity. Build a
small adversarial set: (a) masked copy, (b) unmasked copy, (c) copy with the
wrong famous name attached, and report how often the top archetype follows
the reputation instead of the wording.

### 2.2 Jungian and brand-archetype concepts not yet in the scorer

Stay inside the Mark and Pearson twelve for the product. Enrich the *rubric*
with material the repo already surveyed, and be explicit where a concept
would be a different product.

| Concept | Status in the repo | Suggested use |
|---|---|---|
| Twelve brand archetypes, scored independently | Built | Keep. This is the product. |
| Single / Mixed / Confused | Built, uncalibrated | Keep, and split "no signal" from "several voices." |
| Intended vs actual | Built in the coach and in visualization 03 | Keep. |
| Four motivation groups (Independence, Mastery, Belonging, Stability) | Drawn, not formally assigned | Adopt the nine-wheel consensus grouping already tabulated in [research/expert-mappings/motivation-groups.csv](research/expert-mappings/motivation-groups.csv), write it into `docs/archetype-system.md`, and use it as a roll-up, not as a replacement for the twelve. One wheel (`w03`) disagrees; record that. |
| Shadow / drift vs category error | Described in [docs/existing-material.md](docs/existing-material.md); not scored | Add a shadow flag *orthogonal* to the twelve scores: "this still reads as Hero, and the tone has soured toward arrogance." Needs shadow cues in the trait table. Do not overload Confused to mean shadow. |
| Five-input reading (copy, visuals, refusals, customer treatment, crisis) | Named as a limit | Say it on every result. Phase 2–3 work should score those inputs separately and show agreement or tension, as the multimodal audit design already proposes. |
| Desire, fear, strategy, trap, gift, voice markers | Only the Ruler profile exists | Finish a trait table for all 12 before any further prompt rewrite. This is also what the Archetype reference screen in the wireframes needs. |
| Rebel vs Outlaw naming | Decided: display name is Rebel; Outlaw is an alias | Keep that decision in `_archetypes.md`, and accept both on input. The book, the Nina skill, and Madison still say Outlaw. |
| Psychological types (introversion / extraversion, four functions) | Not in the product, and should not be silently merged with the twelve | Jung's typology is a different system from Mark and Pearson's brand archetypes. Do not score MBTI or cognitive functions and report them as archetypes. A later "types" module, if any, must be labeled as such. |
| Individuation, active imagination, dream-series work | Not in the product | Interesting as a possible later BrandMythos or research module (see §3.3 and §4). Not a v2 copy-test feature. |
| PMAI-style self-assessment | Mentioned as a competitor in [docs/competitive-analysis.md](docs/competitive-analysis.md) | The planned five-question quiz is an *intent* instrument, not a validated PMAI equivalent. Do not claim clinical or psychometric validity for it. |

The first concrete artifact to write is the missing trait table: for each of
the twelve, one page with motivation, motto, desire, fear, strategy, gift,
shadow, typical voice markers, "sounds like" lines, "does not sound like"
lines, confusable neighbors (Creator vs Magician, Hero vs Rebel, Caregiver vs
Innocent, Sage vs Explorer), and two or three short public-domain or
permissioned example passages. Put it in `docs/` and include it from the
prompts as `{{ARCHETYPES}}` so the table and the model see the same text.

### 2.3 Prompt and LLM-pipeline design

The current prompts are short, disciplined, and already do several hard
things well: they demand verbatim quotes, forbid using brand reputation,
treat the copy as untrusted data, return strict JSON, and leave the label to
a fixed rule rather than the model
([extractor.md](assignments/04-scale-and-intelligence/pipeline/prompts/extractor.md),
[scorer.md](assignments/04-scale-and-intelligence/pipeline/prompts/scorer.md),
[coach.md](assignments/04-scale-and-intelligence/pipeline/prompts/coach.md)).
Keep that shape. Improve the *reference* they share, and then the evaluation
loop around them.

Suggested changes, in priority order:

1. **Expand `{{ARCHETYPES}}`** from 13 lines to the trait table above,
   including shadows and negative examples. The 06a / Assignment 4 code
   already injects `_archetypes.md` into every agent; one file change reaches
   all three.
2. **Give the extractor permission to tag a phrase as Unclear** or to skip
   it, and to name *confusable* alternatives ("this could be Creator or
   Magician") without forcing a single tag. The Nike/NASA coding rules are a
   good model.
3. **Ask the scorer for a one-line rationale plus supporting and opposing
   evidence IDs**, not only twelve integers. The company-audit contract
   already specifies this; the paste pipeline does not yet store it.
   Rationale text should be treated as explanation, never as a second score.
4. **Keep the Voice Coach in the "flag, do not rewrite" role for v2**, which
   matches the product requirements ("Rewriting copy to fit an archetype is
   out of scope for v2") and the current `coach.md`. The older Madison
   description in [docs/agent-architecture.md](docs/agent-architecture.md)
   still mentions line-by-line rewrites; that difference is recorded and
   should be closed in the docs so it does not reappear in a prompt.
5. **Version prompts and the label rule** in the hand-off object
   (`prompt_version`, `rule_version`, `model`). Reproducibility later
   depends on it. The hand-off is already versioned as `schema_version: 1.0`;
   extend it rather than breaking it.
6. **Test prompt changes on a frozen probe set** (the 12 repeated texts plus
   a held-out slice of the 179 records) and report consistency and
   excerpt-level agreement *before* and *after*. Do not edit prompts in
   response to a single surprising report.
7. **When a public service is offered, stop depending on `claude -p` as the
   only backend.** [jung.py](assignments/04-scale-and-intelligence/pipeline/jung.py)
   is honest that this is a personal Claude Code login. A thin model adapter
   (CLI now, API later) is what "model-neutral" actually requires.

### 2.4 Evaluation and validation

Assignment 2 already proposed the right skeleton. Fill it in, and add the
measurements that Assignment 4 showed were missing.

**Human agreement, with the human-human ceiling visible.**

- Recruit at least three brand strategists (or trained annotators using the
  trait table) to label a stratified set of excerpts: all 12 archetypes, both
  short and long copy, mixed and low-signal cases, and the 12 texts already
  used for repeat-run checks.
- Each item gets: a primary archetype or Unclear; an optional secondary;
  optional shadow flag; and a comment. Blind to the model and to Nina's
  brand-level label.
- Report (a) Jung AI vs the majority human label, (b) Jung AI vs each rater,
  and (c) rater vs rater. Assignment 2's 70% target is only meaningful once
  (c) is known. If the strategists agree with each other only 60% of the
  time, 70% "accuracy" is not an honest goal.
- Use chance-corrected agreement for the 12-way (and 13-way, with Unclear)
  labels. Krippendorff's α is a good default because it handles missing
  ratings; Fleiss' κ can be reported on the complete subset. This matches
  the spirit of the company-audit acceptance checks already written in
  [agents/company-social-archetype-audit/README.md](agents/company-social-archetype-audit/README.md).
- Also collect pairwise confusions (Creator/Magician, Hero/Rebel, and so on).
  The 0-for-3 Innocent, Rebel and Magician rows are exactly the kind of
  pattern a confusion matrix would make usable.

**Repeat-run and cross-model agreement.**

- Keep the Assignment 2 protocol: five runs, 9 of 10 texts must hold top
  archetype *and* label — or formally revise the target in the PRD once the
  median-of-three procedure is measured.
- Add a probe that is re-run whenever prompts, models, or thresholds change.
- Run the same frozen inputs on at least two other models (one stronger
  model in the same family, and one different vendor or an open model).
  Report top-archetype agreement and per-archetype score correlation. A
  "model-neutral" product needs this number, not only a sentence in the PRD.
- Temperature, if the backend exposes it, should be pinned and recorded.

**Test sets.**

- Freeze a *development* set (prompt work, threshold hunts) and a *held-out*
  set (final numbers only). The 179 records plus the 36 Nike/NASA passages
  are a start, but they are not a test set until the split and the
  excerpt-level labels exist.
- Include known traps: sale banners, cookie banners, app feature lists,
  sarcastic lines, quoted competitor copy, bilingual pages, and copy that is
  not brand voice (legal notices, recipes). Assignment 2 already lists
  several of these as edge cases.
- Do not treat the 177 published-wheel assignments as a gold set. The
  expert-mappings README already warns that the wheels copy each other, that
  each brand gets one slice, and that Apple is Creator on seven wheels,
  Magician on Nina's board, and era-dependent in the book.

**Claims hygiene, which the repo already does well and should keep.**

- Continue to say "agreement," not "accuracy," when the reference is one
  strategist's brand-level label.
- Do not report the 0–100 alignment scores as probabilities or as "percent
  of the copy."
- Do not treat "high / medium / low" confidence as a calibrated probability
  until it is actually calibrated (the company-audit write-up already says
  this).
- Quote denominators: "15 of 37 brands," "8 of 12 texts," "7 of 12 sampled
  campaign passages."
- Keep the rule that a result is evidence, not a verdict, on every report —
  the Assignment 4 reports already end this way.

---

## 3. Where data can come from

Sources below were checked on 30 November 2026 (America/New_York). Project
Gutenberg's website returned HTTP 503 ("Temporarily Down for Maintenance")
from this environment at that time; Gutenberg titles and public-domain status
were confirmed from Project Gutenberg catalog entries and from copies that
did load. The Multilingual Folk Tale Database (`http://www.mftd.org/`) did
not load (HTTP 500). A live Wayback CDX query also failed here on a TLS
error; the official CDX documentation did load. Do not treat any of these
sources as a right to republish other people's full text in this repo.

### 3.1 Operational data for the current product (highest priority)

This is the data the scorer actually needs: dated, attributable brand
language, with channel and genre recorded, plus independent labels on the
same pieces.

| Source | What it offers | Licence / access / caveats | Why it matters here |
|---|---|---|---|
| The existing Jung AI corpus | 179 clean, English, 20–120 word excerpts from 93 of 96 board brands, with URL and fetch date | Already in [assignments/03-data-pipeline/data/](assignments/03-data-pipeline/data/). The brand text itself remains the brand's copyright; the repo stores short excerpts. Collection respected `robots.txt` and skipped blocked paths. | First calibration set. Extend it (longer documents, more Rebel/Innocent coverage, more than one date) rather than replacing it. |
| Brand home pages, press rooms, and official blogs | First-party voice | Public pages are still copyrighted. Continue to honour `robots.txt`, rate limits, and the project's "one page, short excerpt, save the URL" practice in [assignments/03-data-pipeline/README.md](assignments/03-data-pipeline/README.md). Do not scrape behind logins. | The main input. Prefer official "news" / "stories" rooms over marketing landing pages when the question is campaign voice. |
| Apple iTunes Search API | App descriptions written by the seller, plus a release date | Public, no key. Current partner documentation: [https://performance-partners.apple.com/search-api](https://performance-partners.apple.com/search-api) (HTTP 200). The live Search endpoint `https://itunes.apple.com/search` responded 200 in this check. Keep the existing seller-name match so a similarly named app is not treated as the brand. | Already used (71 clean records). Useful when a home page is blocked. |
| Brand RSS and official podcast feeds | Show descriptions and dated posts | Public feeds, still copyrighted. The collector already skips hosts whose `robots.txt` cannot be read. | Already used (31 clean records). Good for a "storytelling" channel distinct from the home page. |
| Internet Archive Wayback Machine, CDX API | Dated snapshots of the same official URLs, which is what a drift chart actually needs | Documentation: [https://github.com/internetarchive/wayback/blob/master/wayback-cdx-server/README.md](https://github.com/internetarchive/wayback/blob/master/wayback-cdx-server/README.md) (HTTP 200). Follow Internet Archive terms and rate limits; snapshots do not cancel the original site's copyright or `robots.txt`. Fetch dates in the current corpus are not original publication dates — the Nike/NASA notes already warn about this. | The missing piece for [visualizations/04-drift-over-time.svg](visualizations/04-drift-over-time.svg) and [09-time-series.svg](visualizations/09-time-series.svg) to be drawn from evidence rather than fiction. |
| Approved official social exports, via Social Media Agent | Captions and metadata for a company audit | Designed, not implemented, in [agents/company-social-archetype-audit/](agents/company-social-archetype-audit/). Upstream collectors live in [https://github.com/nikbearbrown/social-media-agent](https://github.com/nikbearbrown/social-media-agent). Only official publisher accounts; no comments, no private accounts, no audience profiling. | The right path for Phase 2 channel grids, not ad-hoc scraping of Instagram or LinkedIn. |
| Common Crawl | Broad web text that *might* include brand sites | [https://commoncrawl.org/](https://commoncrawl.org/) (HTTP 200). The crawl is redistributable, but the *pages* remain under their own copyright and may be stale, boilerplate-heavy, or not official. | A fallback for discovering official URLs or building a *background* corpus for the consistency axis, not a first-choice brand canon. |
| Published brand-archetype wheels, already transcribed | 177 assignments, 105 brands, plus four-group tables | [research/expert-mappings/](research/expert-mappings/). The images were rightly not committed (third-party artwork and logos). Origins are mostly unknown; the wheels are not independent. | Use as hypotheses and as a map of practitioner disagreement (Apple, Chanel, Dior, National Geographic), not as training labels. |
| Spangenberg (2021), *Brand Archetypes*, Ph.D. dissertation, University of Washington | One of the few academic treatments of brand archetypes as a measurable construct | [https://digital.lib.washington.edu/researchworks/items/c15713ba-a19c-4da6-9ca8-2758d42560e1](https://digital.lib.washington.edu/researchworks/items/c15713ba-a19c-4da6-9ca8-2758d42560e1) (HTTP 200). Already cited in [docs/consistency-second-axis.md](docs/consistency-second-axis.md). Follow the item's stated licence and citation terms; it is a dissertation, not a data dump. | Method and construct-validity background for calibration, not a labeled copy set. |
| Roy, Datta and Basuroy, "Tell Me Something I Don't Know" / web brand consistency (preprint 2020) | Research on measuring consistency of brand personality in web text | [https://arxiv.org/abs/2011.09754](https://arxiv.org/abs/2011.09754) (HTTP 200). Already cited in the consistency audit. arXiv e-prints are preprints; check the published version's licence before redistributing text. | Precedent for the second axis, not for archetype gold labels. |
| New human labels collected for Jung AI | Excerpt-level primary/secondary/Unclear/shadow codes | Collect under a written consent and annotation guide; decide in advance whether labels can be published. | This is the single most valuable dataset the project does not yet have. |

**What not to use as brand voice.** Wikipedia and other encyclopedia
summaries (already excluded in Assignment 3). Customer reviews, Reddit
brand threads, and press *about* the brand, unless the question is audience
perception rather than the brand's own voice. Unofficial "logo wheel" blogs
as if they were independent expert panels.

**A note on BrandMythos and the book.** Chapter 5 of *Branding and AI*
([https://github.com/nikbearbrown/branding-and-ai/blob/main/chapters/05-brand-archetypes-as-a-system.md](https://github.com/nikbearbrown/branding-and-ai/blob/main/chapters/05-brand-archetypes-as-a-system.md),
HTTP 200) is already the richest shadow and drift table the project has.
Margaret Mark and Carol S. Pearson, *The Hero and the Outlaw* (McGraw-Hill,
2001), and Pearson's *Awakening the Heroes Within* (1991), remain in
copyright. They can be cited and used for method; they cannot be copied into
a prompt corpus or redistributed.

### 3.2 Theoretical sources for the rubric (Jung and typology)

These sources help write the trait table and keep the "Jung" in Jung AI from
being only a marketing name. They are a poor fit as training text for a
brand-copy classifier: the language is early-twentieth-century psychological
prose, not taglines.

**Public domain in the United States (publication year 1930 or earlier, as of
2026), with a translation-copyright caveat.** A US-public-domain German
original does not automatically free a later English translation. Jung died
in 1961, so in life-plus-70 jurisdictions his works generally remain in
copyright until 1 January 2032. Anyone building a public demo outside the
US needs local advice before bundling even the "PD in the US" texts.

Checked, usable starting points:

- *Psychology of the Unconscious* (English translation by Beatrice M. Hinkle,
  New York: Moffat, Yard, 1916), the authorized translation of *Wandlungen
  und Symbole der Libido*. Project Gutenberg lists it as ebook 65903 and
  marks it public domain in the USA
  ([https://www.gutenberg.org/ebooks/65903](https://www.gutenberg.org/ebooks/65903);
  the catalog page was in maintenance, HTTP 503, at check time). A 1916 scan
  is also on the Internet Archive, e.g.
  [https://archive.org/details/psychologyofunco16jung](https://archive.org/details/psychologyofunco16jung).
  Jung later rewrote this book as *Symbols of Transformation* (1952), which
  is **not** public domain.
- *Psychologische Typen* (Zürich: Rascher, 1921), the German original of
  *Psychological Types*. Project Gutenberg lists it as ebook 61543
  ([https://www.gutenberg.org/ebooks/61543](https://www.gutenberg.org/ebooks/61543);
  also 503 at check time). This is typology (introversion, extraversion, the
  four functions), not the twelve brand archetypes.
- *Psychological Types*, English translation by H. G. Baynes (1923). Works
  published in the US in 1923 entered the US public domain on 1 January 2019.
  A scanned copy is on the Internet Archive:
  [https://archive.org/details/psychological_types](https://archive.org/details/psychological_types)
  (HTTP 200). Later Bollingen / Hull translations are a different, still
  copyrighted, edition.
- *Collected Papers on Analytical Psychology* (early English collection,
  mid-1910s). A scan is on the Internet Archive:
  [https://archive.org/details/collectedpaperso00junguoft](https://archive.org/details/collectedpaperso00junguoft)
  (HTTP 200). Confirm the edition year and translator before treating a
  particular file as public domain.

**Still in copyright, do not ingest as a corpus.**

- *The Collected Works of C. G. Jung*, Bollingen Series, published by
  Princeton University Press (and Routledge in some territories). The Hull
  translations and the collected edition are mid- to late-twentieth-century
  and remain in copyright. Princeton's permissions page is
  [https://press.princeton.edu/resources/permissions](https://press.princeton.edu/resources/permissions)
  (the press site returned a challenge page, HTTP 403, from this environment;
  the URL is the standard permissions entry point).
- *Symbols of Transformation* (1952), *Aion*, *Mysterium Coniunctionis*,
  *Memories, Dreams, Reflections* (1961/1963), and *The Red Book* (2009).
  The Red Book in particular is tightly controlled.
- The Pearson-Marr Archetype Indicator (PMAI), the closest *validated*
  instrument for a twelve-archetype self-report, published by the Center for
  Applications of Psychological Type and offered at
  [https://www.storywell.com/](https://www.storywell.com/) (HTTP 200). Item
  text, scoring keys, and reports are licensed. Do not scrape, copy, or
  "reimplement" PMAI items in the Find your archetype quiz. Jung AI's quiz
  can be an informal intent survey; it should not claim PMAI equivalence.
  [docs/competitive-analysis.md](docs/competitive-analysis.md) already
  positions PMAI correctly as a one-time self-assessment, not a copy monitor.

**MBTI and typological datasets.** The Myers-Briggs Type Indicator is a
trademarked, copyrighted instrument and is not the same system as the twelve
brand archetypes (it is a popularization of ideas from *Psychological
Types*). Forum-scraped "MBTI datasets" (for example posts labeled by
self-typed users) have consent, copyright, and validity problems, and would
teach the model a different construct. They are not recommended as Jung AI
training data.

### 3.3 Adjacent sources, only if the project later adds a symbol or dream module

The sources the name "Jung AI" often leads people to expect — dream series,
archetypal images, folklore — are real, and several are research-grade. They
would support a *different* product (or a BrandMythos "Lore" module), not the
copy test. If that module is ever scoped, these are verified starting points.

| Source | What it is | Access and constraints | If used at all |
|---|---|---|---|
| DreamBank | 20,000+ anonymized dream reports (the site's own materials also mention 25,000+ English and 5,000+ German in later write-ups), searchable, with some series prefaces and built-in sampling. Run by Adam Schneider and G. William Domhoff, UC Santa Cruz. | [https://dreambank.net/](https://dreambank.net/) (HTTP 200). Public reports are anonymized. This is a *search and analysis site*, not a bulk open dump. A coding-search utility exists for serious research; the site asks that people contact them for access. Do not scrape the search results into this repo. | Symbol-frequency baselines or methodological practice, never as "brand archetypes in dreams," and never as a consumer dream-interpretation feature without a separate ethics review. |
| Hall / Van de Castle coding system | Standard quantitative content analysis for dream reports (characters, social interactions, emotions, settings, and so on), with published norms. | Coding rules: [https://dreams.ucsc.edu/Coding/](https://dreams.ucsc.edu/Coding/) (HTTP 200). The 1966 book is long out of print; the online rules are provided so the system can still be used consistently. Inter-rater training is expected. | A model for *how* to write a reliable coding manual for Jung AI's own excerpt labels, even if the categories themselves are not imported. |
| ARAS (Archive for Research in Archetypal Symbolism) | About 18,000 images and 20,000 pages of commentary on mythological and symbolic images. | [https://aras.org/](https://aras.org/) (HTTP 200). Full archive access is membership-only ([https://aras.org/become-member](https://aras.org/become-member), HTTP 200; regular membership listed at $100/year at check time). The membership page states use is for **non-commercial** purposes (personal growth, research, education, or qualifying Jungian-institute work) and limits machines and redistribution. Images cannot be treated as an open training set or shipped inside a commercial Jung AI feature. | A research library for a human writing symbol notes or a Phase 2 visual rubric, under ARAS's agreement, not a scrapeable corpus. |
| Aarne–Thompson–Uther (ATU) tale-type index and open folktale text | ATU (Uther, 2004, FF Communications, Academia Scientiarum Fennica) is the standard classification of international tale types. The classification volume is copyrighted. | An open, ATU-oriented text corpus that did load: Hagedorn and Darányi, "Bearing a Bag-of-Tales," *Journal of Open Humanities Data* (2022), [https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.78](https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.78) (HTTP 200), data at [https://doi.org/10.5281/zenodo.6575263](https://doi.org/10.5281/zenodo.6575263) (HTTP 200), code at [https://github.com/j-hagedorn/trilogy](https://github.com/j-hagedorn/trilogy) (HTTP 200). It converts the Ashliman Folktexts collection; respect that collection's terms as well as the dataset licence. The Multilingual Folk Tale Database ([http://www.mftd.org/](http://www.mftd.org/)) did not load (HTTP 500) at check time. Harvard's folklore guide remains a good map: [https://guides.library.harvard.edu/c.php?g=1153484&p=8420499](https://guides.library.harvard.edu/c.php?g=1153484&p=8420499) (HTTP 200). | Useful if BrandMythos ever builds a "motif and tale-type" lore tool. Not brand-copy ground truth. |
| Project Gutenberg folklore and myth (Grimm, etc.) | Public-domain tale and myth texts, US PD | [https://www.gutenberg.org/](https://www.gutenberg.org/) (site in maintenance at check time). Confirm each ebook's US-PD notice. | Background corpus for a symbol-amplification experiment, with the same jurisdictional caveat as the Jung texts. |
| Reddit r/Dreams | Contemporary, first-person dream reports | Subreddit: [https://www.reddit.com/r/Dreams/](https://www.reddit.com/r/Dreams/) (HTTP 200). Reddit's Data API Terms: [https://redditinc.com/policies/data-api-terms](https://redditinc.com/policies/data-api-terms) (HTTP 200). Access requires Reddit's approval and compliance with those terms, the User Agreement, and rate limits. Commercial use, scraping, and AI-training use need the permission those terms describe; do not assume posts are free to download or to train on. Posts are personal, often sensitive, and only lightly anonymized. | Not recommended for v2, and probably not for any consumer feature. If used in a research protocol, get Reddit's API approval, the subreddit's permission if required, IRBs as applicable, and a plan for consent, redaction, and retention. |
| Personal journals, dream diaries, LinkedIn drafts, résumés | The personal-brand track already invites this kind of text | Collect only with explicit, informed consent; default to no retention (already the PRD's rule for personal copy). Offer a local-only mode. Do not use a person's writing to infer clinical states, personality disorders, or "who they really are." | The product may *read* this text if the user pastes it. It should not *harvest* it. |

---

## 4. Visualizations

The gallery in [visualizations/](visualizations/) and the notes in
[docs/visualizations.md](docs/visualizations.md) are already ahead of most
of the pipeline. The problem is not a lack of ideas. It is that most SVGs
are still drawn from made-up scores, while the real numbers live in
Assignment 4 hand-offs and in the Nike/NASA TSVs, and the local web app
draws only the wheel and a score table.

### 4.1 What to do with the views that already exist

Wire the existing views to real hand-offs, and keep the encoding rules the
gallery already set (fixed archetype order, independent scores ≠ shares,
visible denominators, missing data ≠ zero, color not used as the only
identity cue).

| View | File | Next step |
|---|---|---|
| Twelve-spoke wheel (Single / Mixed / Confused as shapes) | [01-archetype-wheel-three-labels.svg](visualizations/01-archetype-wheel-three-labels.svg); already reused for real scores in Assignment 4 reports and in 06a | Add a confidence / range band from the three readings in `engine.py`, so a shaky spike does not look as certain as The Economist's Sage. |
| Blend / composition bar | [02-blend-bar.svg](visualizations/02-blend-bar.svg) | Only use this when the input is passage-level codes with a denominator, as in the pilot. Do not build it by normalizing the twelve alignment scores. |
| Intended vs actual | [03-intended-vs-actual.svg](visualizations/03-intended-vs-actual.svg) | Bind it to `coach.intended_archetype` vs the median scores. Compare with a *stated* intent, not a third-party brand label — the gallery already says this. |
| Drift over time; channel grid; time-series; stacked area; seasonal roses | [04](visualizations/04-drift-over-time.svg), [05](visualizations/05-channel-grid.svg), [09](visualizations/09-time-series.svg), [13](visualizations/13-composition-through-time.svg), [10](visualizations/10-seasonal-roses.svg) | Need a dated, multi-document corpus that does not yet exist. Wayback snapshots of official URLs (§3.1) are the realistic next data. Break lines at missing periods. |
| Four-motivation balance | [06-motivation-balance.svg](visualizations/06-motivation-balance.svg) | Blocked on the formal group assignment in §2.2. Once that is written down, this is a good first-read view. |
| Phrase / evidence strip | [07-phrase-evidence.svg](visualizations/07-phrase-evidence.svg); partly present in 06a as underlined copy | Show phrases that appeared in at least two of three readings more strongly than one-off quotes (`engine.py` already separates these). Include Unclear. |
| Ternary pull map | [08-ternary-mix.svg](visualizations/08-ternary-mix.svg) | Useful for Mixed results. Always print what share of the sample the three displayed archetypes cover. |
| Archetype fit vs consistency | [11-archetype-and-consistency.svg](visualizations/11-archetype-and-consistency.svg) | Keep the axes separate, as [docs/consistency-second-axis.md](docs/consistency-second-axis.md) insists. Do not draw this until there is a real consistency score. |
| Taxonomy key and evidence cards | [12-taxonomy-and-evidence-cards.svg](visualizations/12-taxonomy-and-evidence-cards.svg) | Feed this from the trait table, not from logos. Logos and example brands are interpretations. |
| Nike / NASA pilot (bars, heatmap, roses) | [visualizations/archetype-evidence/](visualizations/archetype-evidence/) | The coding standard to extend: two annotators, agreement, a pre-registered roster, and more than two organizations. |

### 4.2 Views the repo does not yet have, and actually needs

These are the missing analytic pictures, grounded in the current product.

1. **Uncertainty wheel or table.** Lowest, median, and highest score per
   archetype across repeated readings. The 06a "How steady is this reading?"
   block is the start of this; it should be a first-class visual, because
   instability is the main quality failure already measured.
2. **Confusion matrix and disagreement map.** Human vs Jung AI, human vs
   human, and model vs model, over the twelve labels. This is how the
   Creator bias and the missing Rebel / Innocent tops become visible to a
   non-analyst.
3. **Threshold plot.** A histogram of lead-over-second and top score, with
   the 50 and 15 lines drawn on it, produced from `runs/analysis.json`. This
   is the picture needed to decide whether to move the lines.
4. **Marker co-occurrence network.** Nodes are the extractor's `marker`
   strings (or archetypes); edges are phrases or documents in which two
   markers appear together. This is a *linguistic-marker* network, not a
   mythic-symbol graph. It would show, for example, whether "make" and
   "reimagine" are pulling Creator and Magician as a pair. Libraries:
   Python `networkx` for the graph, plus a small SVG or [vis-network] /
   Observable plot for display. Keep it inspectable: clicking an edge should
   open the phrases, the way the pilot's evidence strip does.
5. **Style-vs-topic embedding map, for the consistency axis only.** A 2-D
   projection (UMAP or t-SNE, or even PCA on interpretable stylometric
   features) of a draft against the brand's own corpus and a background
   corpus. The consistency notes already warn that off-the-shelf sentence
   embeddings measure topic first. Start with the interpretable feature
   vector those notes sketch (function words, sentence length, we/you
   ratio), which is also easier to explain in the UI. Libraries: `numpy`,
   `scikit-learn`, optionally `umap-learn`; plot with the existing SVG
   toolkit or Vega-Lite. Do not ship this as an archetype plot.
6. **Shadow annotation on the wheel.** A second, inner tick or a verbal flag
   when the primary archetype is present and the shadow cues fire. Only
   after the trait table includes shadows and annotators have labeled them.

### 4.3 Views that belong to a later, explicitly scoped module

A **symbol-amplification map** (a motif at the centre, with cultural and
textual amplifications around it, in the ARAS or Jungian-commentary sense)
and a **dream-series timeline of individuation** would be genuine Jungian
visualizations, and they would be misleading if attached to a Nike homepage
score. If BrandMythos or a research track takes them up, ARAS (under its
non-commercial terms), DreamBank (by agreement, not by scrape), and the
Bag-of-Tales / ATU corpus are the right data, and a timeline should show
dated texts in one person's or one tradition's series, not a brand campaign
calendar relabeled as individuation.

### 4.4 Libraries and engineering for graphics

The repo's current choice — Python standard library plus hand-written SVG,
importable into Figma — is a good fit and should remain the source of static
gallery images (`visualizations/make_svgs.py`, `make_options.py`,
`archetype-evidence/make_pilot.py`). For interactive results in the 06a /
v2 interface, add a small, dependency-light layer rather than a new
framework:

- Continue to render the wheel and phrase strip as SVG on the page (already
  the 06a pattern).
- Vega-Lite or Observable Plot if a later notebook or internal dashboard
  needs linked brushing between a heatmap and an evidence table.
- `networkx` for marker graphs; export SVG, do not require a JavaScript
  build for the first version.
- The `branding-and-ai` chapter already has D3 figures; reuse patterns from
  there if a richer web view is needed, but do not make D3 a dependency of
  the scoring pipeline.

---

## 5. Engineering, tests, reproducibility, and UI

**Lift the working code out of the assignments folder without breaking the
assignment record.** Today the real scorer lives under
`assignments/04-scale-and-intelligence/pipeline/`, the interface imports it
with a `sys.path` hack, and Assignment 6B reuses it again. A clean layout,
once Nina and Nik agree it will not scramble the course trail, would be
something like:

```
src/jung_ai/          # jung.py, prompts, label rules, hand-off schema
docs/                 # already exists
research/             # already exists
visualizations/       # already exists
agents/               # specifications, as now
data/                 # a single cleaned corpus, not two copies (03 and 06b)
assignments/          # leave the worked assignments as the historical record
```

Until that move happens, add a short "where the runnable tool actually is"
section at the top of the root README. Right now a reader of
[agents/pasted-copy-scorer/README.md](agents/pasted-copy-scorer/README.md)
is told the export is not in the repo, while Assignment 4 contains the
tested workflow.

**Reproducibility.** Pin prompt versions, rule versions, model ids, and
decoding settings in every hand-off. Keep `model-calls.jsonl` and
`check_handoff.py` as they are. Add a `scripts/reproduce_probe.py` that
re-runs a frozen JSONL of inputs (no network collection) and writes a diff
against saved scores. Record that Claude Code headless and an official API
are not guaranteed to match.

**Tests.** Keep the fake-model error tests, and add:

- Contract tests on a folder of saved hand-offs (already almost there).
- Phrase-grounding tests: a copy containing a planted sentence must be
  quoted exactly if the extractor returns it; a hallucinated phrase must be
  dropped.
- Label-rule unit tests for the twelve-score → Single / Mixed / Confused /
  (proposed) Insufficient cases, including ties and scores on the 50 and 15
  lines.
- A small regression probe: The Economist, Adidas, and TOMS held a Single
  label and the same top archetype across three runs. Those should not
  silently flip after a prompt edit. IKEA and Pinterest are the known
  unstable cases; they belong on a watch list, not a pass/fail list, until
  thresholds change.

**UI.** The 06a app is the right v2 starting point: it already follows the
wireframes, masks names, explains errors in plain language, shows all twelve
scores, and reports spread. Still open, and already listed in that README:

- A public host and a model backend that does not use a personal CLI login.
- The Find your archetype quiz (five questions, two tracks) — design it as
  an intent survey, with a clear "this is not a personality test and not
  PMAI" line.
- Whether pasted text is retained; the current build saves nothing locally
  but still sends text to a model provider. That has to be written on the
  paste screen.
- One-at-a-time analysis and a queue.
- Accessibility is already a requirement and has contrast work in
  Assignments 8 and 9; keep it as a gate, not a polish item.

**Other engineering debt worth scheduling.** Choose a licence (the README
currently reserves all rights). Add a root `.gitignore` and a `pyproject.toml`
if the package is lifted out of `assignments/`. Resolve the missing
`research/brand-breakdowns/` link. Avoid a third copy of the 179-record
corpus. Do not commit credentials, Slack webhooks, or live customer copy.

---

## 6. Ethics and claims

Much of this is already in the PRD and the agent specs. It should be
repeated on the interface, not only in the docs.

- **Jung AI is not therapy, not a clinical instrument, and not a personality
  test.** Results describe how a piece of writing presents a brand or a
  person, not who the writer is, and not a diagnosis. That sentence belongs
  on the result screen for the "Me" track, and anywhere a quiz result is
  shown.
- **Do not offer dream interpretation, shadow work, or individuation
  guidance** unless the project is explicitly redesigned, staffed, and
  reviewed for that use. The name will attract that expectation.
- **Personal copy is not saved by default**, and should not be used to
  improve the model unless the user opts in, in writing, for that use.
  Sending the text to a third-party model provider is already a disclosure
  issue for a public app ([06a README](assignments/06a-wrap-your-tool/README.md)).
- **Informed consent** for any user study is already drafted in
  [assignments/06a-wrap-your-tool/test-kit/](assignments/06a-wrap-your-tool/test-kit/).
  Use it. Do not invent session results.
- **Brand text is copyrighted.** Short excerpts for analysis, with URLs, are
  the practice to keep. Do not republish full pages, or treat Common Crawl
  or Wayback snapshots as a licence to ship a brand's copy in a demo.
- **Corpus-grounded "sounds like [brand]" has a dual-use problem** already
  stated in [docs/consistency-second-axis.md](docs/consistency-second-axis.md):
  the same score is a gradient for imitating a brand. Keep cross-brand
  comparison diagnostic, and do not add "rewrite this to sound like Apple."
  Scope that feature to organizational brands.
- **ARAS, DreamBank, PMAI, Reddit, and published wheels all have tighter
  terms than "it is on the internet."** See §3.
- **"Jung AI" as a name** is already flagged for trademark review in the
  PRD. It also risks over-claiming a connection to analytical psychology
  and to Jung's estate or institutes. Keep the scholarly lineage accurate:
  Jung → (via archetypal theory) Pearson and Mark's brand-archetype system →
  this copy monitor.
- No private personal data was found in the repo during this review. Keep
  it that way: no customer pastes, no journal uploads, no API keys.

---

## 7. Prioritized roadmap

### Quick wins (days to a small number of weeks)

1. Write the twelve-archetype trait table (markers, shadows, negative
   examples, confusable neighbors) into `docs/`, and include it as
   `{{ARCHETYPES}}`. This is the single change most likely to move Rebel,
   Innocent, and Magician, and to reduce the Creator pull.
2. Formally assign the four motivation groups in
   `docs/archetype-system.md`, using the nine-wheel consensus already
   tabulated, and note the `w03` disagreement.
3. Split "Insufficient evidence" from "Confused," in the label rule and on
   the result screen, without otherwise moving the 50 / 15 thresholds yet.
4. Bind visualization 03 and the evidence strip to real 06a / Assignment 4
   hand-offs, and draw score ranges on the wheel.
5. Reconcile the README, `agents/pasted-copy-scorer`, and Assignment 4 so
   there is one stated "current runnable path." Point at the missing
   `research/brand-breakdowns/` or remove the link.
6. Put the "copy is one input of five; this result is evidence, not a
   verdict; this is not a personality test" wording on the 06a result page.
7. Version prompts and rules in the hand-off object.

### Medium (a full evaluation cycle)

8. Have three strategists (or trained annotators) label a stratified
   excerpt set; report Jung AI vs majority, and human–human agreement, with
   Krippendorff's α and a confusion matrix.
9. Measure whether the median of three readings is itself stable, and
   whether it improves agreement; report this against the Assignment 2
   five-run target.
10. Run the frozen probe on at least two other models.
11. Expand the corpus along time and genre: Wayback snapshots of official
    URLs, more Rebel and Innocent coverage, complete documents rather than
    120-word caps for the research set (the paste box can keep a cap).
12. Add unit tests for the label rule, phrase grounding, and a small
    regression probe.
13. Close the Voice Coach scope in `docs/agent-architecture.md` so it
    matches the PRD and the current prompt (flag, do not rewrite, for v2).
14. Design the five-question quiz as an intent survey, with no PMAI or
    personality-test claims, and no copied PMAI items.

### Ambitious (new measurement, or a new module)

15. Implement corpus-grounded *own-brand* consistency (interpretable
    stylometric baseline first, style embeddings only after a topic-control
    check), and only then consider the "sounds like [peer brand]" feature,
    with the dual-use limit above.
    [docs/consistency-second-axis.md](docs/consistency-second-axis.md) and
    [agents/brand-consistency-audit/](agents/brand-consistency-audit/) are
    the specs.
16. Build the company social audit against approved official exports, with
    caption / image / paired readings kept separate, as designed in
    [agents/company-social-archetype-audit/](agents/company-social-archetype-audit/).
17. Detect shadow drift as a second flag, validated on human shadow labels.
18. Phase 2–3: images and visual identity, against the five-input reading,
    with the same Single / Mixed / Confused / Insufficient schema and the
    same evidence discipline.
19. A public v2 host, with a real model backend, a privacy notice, a queue,
    and the user-testing kit actually run.
20. Only with a separate brief: a symbol-amplification or mythology module
    that uses ARAS (under membership terms), public-domain Jung and folklore
    texts, and, if appropriate, DreamBank by agreement — clearly separated
    from the brand copy monitor, and never presented as therapy.

---

## 8. Suggested reading order inside this repo

If a new contributor is deciding what to do next:

1. [README.md](README.md) and [docs/product-requirements.md](docs/product-requirements.md)
2. [docs/existing-material.md](docs/existing-material.md) (shadows, disagreements, missing trait table)
3. [assignments/04-scale-and-intelligence/README.md](assignments/04-scale-and-intelligence/README.md)
   Part 3 and [runs/analysis.json](assignments/04-scale-and-intelligence/runs/analysis.json)
   (what quality actually looks like today)
4. The three prompts in
   [assignments/04-scale-and-intelligence/pipeline/prompts/](assignments/04-scale-and-intelligence/pipeline/prompts/)
5. [visualizations/README.md](visualizations/README.md) and the
   [Nike/NASA pilot](visualizations/archetype-evidence/)
6. [docs/consistency-second-axis.md](docs/consistency-second-axis.md) and
   [agents/company-social-archetype-audit/README.md](agents/company-social-archetype-audit/README.md)
   for everything that is designed but not built
