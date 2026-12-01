# Is Nike really the Hero and NASA the Explorer? What the wheels say, what the evidence says, what their own text scores as

Research note for Jung AI. Written 30 November 2026. Every number below comes from a file in this
folder or from a source that was opened and read. The last section lists each number and its file.

## Summary

**The question.** Published "brand archetype wheels" say Nike is the Hero, NASA the Explorer, Apple
the Creator. Is there evidence for that, and how do Nike and NASA break down when their own text is
read?

**Short answer.**

1. **The wheels agree with each other, but that is weak evidence.** Nike is the Hero on 8 of 12
   wheels and on none as anything else. NASA is the Explorer on 1 wheel only. The wheels copy each
   other: two of them share 9 of 12 brand assignments. Eight wheels agreeing is not eight
   independent judgments.
2. **The one consumer test found says "blend", not "one archetype".** In a 2021 University of
   Washington dissertation, 157 U.S. adults rated 30 brands. Nike scored Everyman 4.43 and Hero 4.30
   on a 6-point scale: a near tie, with Hero second. Only 12 of the 30 brands had one clearly
   leading archetype. NASA was not in that study. No study was found that tests NASA.
3. **NASA's own text reads as Explorer, steadily.** Across 6 current pages the Explorer middle
   score averaged 73.7 (lowest page 55, highest 85). Explorer was first on 4 of 6 pages and second
   on the other 2. On the about page it was first at every time point from 2003 to 2026. The two
   1990s-style home pages (1997, 2001) did not read as Explorer.
4. **Nike's own text reads as a blend with Hero as the largest part, and it changes a lot by
   page.** Across 5 current pages Hero averaged 44.0 (lowest page 20, highest 75). Hero was first on
   1 of 5 pages, second on 2, and neither on 2. Five pages gave five different top archetypes. Over
   time the about page read as Hero in 2002, 2006 and 2021, and as Creator or Caregiver in 2010,
   2013, 2017 and 2026.
5. **How far to trust this.** NASA: the direction is believable, because it held across pages,
   years and all three readings, and because NASA's subject matter is exploration (so topic and
   voice cannot be separated here). Nike: "Hero is the largest single part of a mixed voice" is as
   far as these 11 texts go. None of this says a wheel is right or wrong. It says how far one
   scorer, reading short excerpts, agrees with the wheels.

What would settle it is at the end of Part D.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` | This document |
| `data/brand-source-assignments.csv` | Part A. One row per source, brand and archetype: 177 wheel rows, Nina's 96, the book's examples |
| `data/brand-agreement.csv` | Part A. One row per brand (158 brands): how many wheels, which archetypes, Nina's board, the book, agree or not |
| `data/motivation-groupings.csv` | Part A. The four motivation groups on each of 10 wheels, lined up with Mark and Pearson's |
| `data/part-a-summary.json` | Part A. Every count quoted in Part A |
| `data/published-evidence.csv` | Part B. 12 items: citation, link, verified or not, what was measured, result, weight |
| `data/excerpts.jsonl` | Part C. The 36 full excerpts with URL, fetch date, page blocks used, word count |
| `data/fetch-log.jsonl` | Part C. One line per page request: URL, robots.txt note, outcome |
| `data/readings.jsonl` | **Part C. The chart file.** One object per scored text in the agreed format (39 rows: 36 scored texts plus 3 copied 2026 time points) |
| `data/readings-detail.jsonl` | Part C. The three single readings behind each middle score |
| `data/model-calls.jsonl` | Part C. One line per model call (216) |
| `data/genre-profiles.csv`, `data/timeseries.csv`, `data/brand-average-profiles.csv` | Part C. Flat tables for charts and checking |
| `data/summary.json` | Part C. Every count quoted in Parts C and D |
| `scripts/` | `part_a_merge.py`, `collect_text.py`, `add_saved.py`, `score.py`, `add_2026_timepoints.py`, `analyze.py` |

Nothing here was committed, pushed or published. Whole pages were not saved in the repository.

---

## Part A. What the published wheels agree on

Sources: 12 wheel graphics (ids w02 to w13, 177 brand assignments, origins mostly unknown), Nina's
strategy board (96 brands) and the *Branding and AI* book's chapter 5 examples (31 brands). The
wheels are "published practitioner wheels", not authorities. One of them, w10, is a fashion-only
wheel and holds 45 of the 177 rows.

### Counts

| | Count |
|---|---|
| Distinct brands on the wheels | 105 |
| On one wheel only | 78 |
| On two or more wheels | 27 |
| Of those 27: every wheel gives the same archetype | 24 |
| Of those 27: split | 3 (Chanel: Lover 3, Ruler 1. Dior: Lover 2, Hero 1. National Geographic: Explorer 1, Sage 1) |

Two of the three splits (Chanel, Dior) come from the fashion-only wheel placing the brand
differently.

Most repeated brands, all unanimous: Dove (Innocent, 9 wheels), Nike (Hero, 8), Rolex (Ruler, 8),
Apple (Creator, 7), Disney (Magician, 7), Harley-Davidson (Rebel, 5), IKEA (Everyman, 5), then TED
(Sage), M&M's (Jester) and The North Face (Explorer) at 4 each.

**The two brands in the question.** Nike: Hero on 8 wheels, Hero on Nina's board, Hero in the book.
NASA: Explorer on **one** wheel (w03). NASA is not on Nina's board and not in the book. "NASA is the
Explorer" rests on a single graphic in this collection.

### Where the wheels, Nina's board and the book disagree

| Comparison | Brands in both | Agree | Partly | Disagree |
|---|---|---|---|---|
| Wheels vs Nina's board | 45 | 40 | 3 (Chanel, Dior, National Geographic: the splits above) | 2 (Apple, Louis Vuitton) |
| Wheels vs the book | 21 | 19 | 1 (Chanel) | 1 (Apple) |
| Nina's board vs the book | 29 | 27 | 1 (Apple) | 1 (Pixar: Magician vs Creator) |

- **Apple** is the clear disagreement. All 7 wheels that show it say Creator. Nina's board says
  Magician. The book says Outlaw when early, Magician when mature, arguably Ruler now.
- **Louis Vuitton**: the fashion wheel says Everyman; Nina's board says Ruler.
- The book also qualifies some agreements by era ("early Coca-Cola", "early Google"), and
  `docs/existing-material.md` lists Oatly, Patagonia and Adobe as partial disagreements between the
  board and the book. Those are not in the book's example column, so they are not counted above.

### The circularity problem

High agreement here does not mean independent confirmation.

- Among the 11 general wheels there are 55 pairs. The closest pair (w02 and w08) shares 9 of 12
  identical brand-to-archetype assignments. Nine pairs share 6 or more. The middle pair shares 4.
- The same famous examples (Nike, Dove, Rolex, Apple, Disney) recur. A brand becomes "the Hero"
  partly because earlier charts used it as the Hero example.
- None of the 12 graphics states a method. No wheel says who judged, from what material, or when.
- So "8 wheels agree on Nike" should be read as "one widely repeated example", not as eight votes.

### The four motivation groups

The wireframes list Independence, Mastery, Belonging and Stability with no archetypes assigned.
Ten of the 12 wheels print four groups.

- **9 of 10 wheels use the same grouping**: Caregiver + Creator + Ruler; Everyman + Lover + Jester;
  Hero + Rebel + Magician; Innocent + Explorer + Sage. These are the same four sets of three that
  the Spangenberg dissertation gives as Mark and Pearson's (her Table 1, "adapted from Mark and
  Pearson 2001"). One wheel (w03) differs on two groups.
- **The group names are not stable.** The Caregiver + Creator + Ruler group is printed as "Provide
  structure" on 5 wheels, "Stability" or "Need for stability" on 3, and "Control" on 1. The Hero +
  Rebel + Magician group is "Legacy" or "Leave legacy" on 4, "Leave a mark" on 3, and once each
  "Pursuit of mastery", "Achievement" and "Adventure". The Everyman + Lover + Jester group is some
  form of "Connection" on all 10. The Innocent + Explorer + Sage group has seven different names
  (spirituality, enlightenment, discovery, purpose, a better world).
- **A mapping for the wireframes that most sources support**: Stability = Caregiver, Creator,
  Ruler. Belonging = Everyman, Lover, Jester. Mastery = Hero, Rebel, Magician. Independence =
  Innocent, Explorer, Sage. No wheel prints the words "Independence" or "Belonging"; those two
  names follow the usual summary of Mark and Pearson's book, which was not opened for this note.
- **A warning from Part B**: when consumers were asked, they did not group the archetypes this way.

---

## Part B. Published evidence

Twelve items were looked for. Seven were opened and read (three in full, four at abstract level).
Four could not be opened and are listed as not verified. One search found nothing. Full detail is
in `data/published-evidence.csv`.

### Verified

| Source | What was measured | Result | Weight |
|---|---|---|---|
| **Spangenberg, K. (2021). *Brand Archetypes*. PhD dissertation, University of Washington.** [Record](https://digital.lib.washington.edu/researchworks/items/c15713ba-a19c-4da6-9ca8-2758d42560e1). Full text read. | Three studies with U.S. adults on Mechanical Turk. 1A (N = 242): how similar are the 66 pairs of archetypes. 1B (N = 200): personality traits per archetype. 2 (N = 157): 30 real brands rated for fit to archetypes, 1 to 6. | People did see the 12 as different: 44 of 66 pairs were rated clearly dissimilar. But the four groups that came out did not match Mark and Pearson's four ("very little overlap"). Only 12 of 30 brands had one clearly leading archetype; 18 were "flexible". **Nike: Everyman 4.43, Hero 4.30. Dove: Lover 4.63, Innocent 4.60. Apple: Creator 5.54, Magician 4.64.** NASA was not tested. | The strongest item found, and the only direct test of single-archetype assignments. Limits: unpublished dissertation, one online U.S. panel, archetypes shown as written profiles, 30 brands. |
| **Aaker, J. L. (1997). Dimensions of Brand Personality. *Journal of Marketing Research*, 34(3), 347-356.** [PDF](https://gwern.net/doc/economics/1997-aaker.pdf). Full text read. | The validated alternative. 631 people rated 37 brands on 114 traits; retest with 81 people; confirmation with 180 new people and other brands. | Five dimensions explained 92% of variance. Test-retest .74 to .77. Cronbach's alpha .90 to .95. | High for "brand personality can be measured reliably". It does not test the 12 archetypes. Nothing opened here shows the archetype model meeting this standard. |
| **Bechter, Farinelli, Daniel & Frey (2016). Advertising between Archetype and Brand Personality. *Administrative Sciences*, 6(2), 5.** [Link](https://mdpi.com/2076-3387/6/2/5) | 102 Executive MBA students rated two hotel commercials with an archetype test and Aaker traits. | One ad read as Hero, one as Lover. For the first, the archetype test said Hero but the trait scores put Magician highest (3.92 vs 3.74). No agreement or reliability figures. | Low. Small, two ads, called preliminary by its authors. |
| **Xara-Brasil, Hamza & Marquina (2018). The meaning of a brand? An archetypal approach. *REGE*, 25(2), 142-159.** [Link](https://revistas.usp.br/rege/article/view/147500). Abstract only. | 537 questionnaires in Portugal, Brazil, Colombia and Peru: do consumers' word and sentence associations match the archetype the literature gives a brand? | "Proximity" reported, stronger for words than sentences, with differences between countries. No figures on the page opened. | Medium-low here, because only the abstract was read. |
| **Eren & Dal (2019). Perceiving brand's personality archetypes: a research about automobile brands. *Karadeniz Uluslararası Bilimsel Dergi*, 43, 39-66.** [PDF](https://dergipark.org.tr/en/download/article-file/814011). Abstract and method read; body is in Turkish. | 557 people, a 12-archetype scale applied to car brands. | Overall alpha 0.97. The factors that came out merged archetypes (sage-hero, explorer-regular guy, innocent-lover) instead of giving twelve. | Low to medium. One country, one category. |
| **Faber & Mayer (2009). Resonance to archetypes in media. *Journal of Research in Personality*, 43(3), 307-322.** [Link](https://scholars.unh.edu/psych_facpub/350). Abstract only. | People's liking for archetypal characters in music, film and art. | Five clusters of archetypes, linked to life themes and media taste. | Low for brands. It is about people's tastes. |
| **Roy, Sural, Chhaya, Natarajan & Ganguly (2021). An Integrated Approach for Improving Brand Consistency of Web Content. *ACM Transactions on the Web*.** [arXiv](https://arxiv.org/abs/2011.09754). Abstract only. | About 300K pages from about 650 Fortune 1000 sites, scored for brand personality traits. | A classifier flags pages that do not match the company's stated personality. | Useful as method and for genre effects. It measures personality traits, not archetypes. |

### Not verified

| Source | Why not | What can be said |
|---|---|---|
| Mark, M., & Pearson, C. S. (2001). *The Hero and the Outlaw*. McGraw-Hill. | Book not opened. | The model's own evidence is a Young & Rubicam BrandAsset Valuator analysis. Web summaries repeat figures for how much better single-archetype brands did. Those figures were not checked against the book or the data, so they are not quoted or used here. The data are proprietary, the analysis was by the model's authors, and no independent replication was found. |
| Pearson-Marr Archetype Indicator (PMAI). [Buros listing](https://marketplace.unl.edu/buros/pearson-marr-archetype-indicatorr.html) | Only a listing that a review exists, and the publisher's own claim of validation. | It measures a person's archetypes, not a brand's. Even a sound PMAI would not validate brand assignments. |
| University of Zagreb thesis (repository object hrstud:2841) | Server refused the request. | Nothing. |
| Haddad, Hamza & Xara-Brasil (2015). Archetypes and brand image: an international comparison. *Australian Journal of Basic and Applied Sciences*, 9(34), 22-31. | Server refused the request. | Nothing. By its title and a search summary it studies Apple, Nike and Nivea from their own communication, so it is the closest study to Part C and worth getting through a library. |
| Any study where a model or several trained people classify brand text into the 12 archetypes and report agreement | Two searches found none. | An absence in a short search, not proof that none exists. |

### What Part B adds up to

- People can tell the 12 archetypes apart as descriptions. That part of the model has support.
- The claim that a well-known brand **is** one archetype has little support. In the one direct
  test, most brands were blends, and Nike's two highest were Everyman and Hero, 0.13 apart.
- The four motivation groups printed on the wheels were not recovered from consumer ratings.
- Nothing found tests NASA.
- The validated tool in this area is Aaker's five-dimension scale, which is a different model.

---

## Part C. Measured breakdowns

### Method

- **Scorer.** The existing Jung AI scorer, unchanged: `assignments/06a-wrap-your-tool/app/engine.py`
  (three readings) over `assignments/04-scale-and-intelligence/pipeline/jung.py` (Pattern Extractor
  and Archetype Scorer prompts). No new prompt. Model `claude-haiku-5-5` through `claude -p`.
- **Three readings per text.** Each text was read three times. The reported score is the middle of
  the three; the range is the lowest and highest. The Single, Mixed or Confused label is the fixed
  rule applied to the twelve middle scores.
- **Brand name masked.** "Nike", "NASA", "Apple" and "Dove" were replaced with `[brand]` before
  scoring. Product and program names (iPhone, MacBook Air, Artemis, Hubble) were not masked.
- **Calls.** 216 model calls for 36 texts (6 each), all returned OK, no retries. Budget was 240. At
  most 3 calls ran at once.
- **Texts.** 36 excerpts of 86 to 150 words, the brand's own public text. 19 are current pages in
  different genres (NASA 6, Nike 5, Apple 5, Dove 3). 17 are older versions of one page type (NASA
  7, Nike 6, Apple 4). Each time series also has a 2026 point, which is the current page already
  scored as a genre text; it was copied, not scored again.
- **Collection.** The Assignment 3 rules: generic client name, robots.txt read first, one request
  per page, short excerpt plus URL and date. Five current texts (Nike and Apple home page and app
  listing, Nike podcast description) were reused from Assignment 3's saved records without a new
  request. Old pages came from the Internet Archive.
- **Which blocks of a page became the excerpt was a human choice.** Navigation, cookie text and
  link lists were left out. Words were never edited. The blocks used are recorded per excerpt.
- **Shares.** `shares` in `readings.jsonl` is each middle score divided by the sum of the twelve,
  as a percentage. **It is a display convenience computed from the independent scores. It is not a
  separate measurement**, and a share can fall only because another archetype's score rose.

Skipped, and why: Nike's own home page gave this collector almost no readable copy, so the
Assignment 3 record of the same page was used instead. Nike's newsroom and Dove's own site returned no readable text (pages built
by script), so no Nike news post was scored, and Dove's three texts come from its owner Unilever's
brand pages. NASA about-page snapshots from 2018 and 2020 held no readable text, so 2016 to 2023 is
a gap. Nike's 2009 snapshot was empty; the 2010 one was used.

### NASA (published: Explorer, on one wheel)

**Blend across 6 current pages** (mean of middle scores; range across pages; range across all
single readings):

| Archetype | Mean | Lowest to highest page | Lowest to highest single reading | Mean share |
|---|---|---|---|---|
| Explorer | 73.7 | 55 to 85 | 48 to 88 | 22.6% |
| Hero | 45.3 | 20 to 68 | 8 to 72 | 13.8% |
| Sage | 45.3 | 30 to 55 | 22 to 62 | 14.1% |
| Magician | 42.8 | 22 to 74 | — | 13.6% |
| Creator | 34.7 | 12 to 58 | — | 10.4% |

**By genre, fetched 30 November 2026:**

| Page | Label | Top two (middle scores) | Explorer middle (range) | Explorer place |
|---|---|---|---|---|
| About page | Mixed | Explorer 78, Magician 70 | 78 (72 to 78) | first |
| Home page | Single | Explorer 84, Sage 50 | 84 (84 to 88) | first |
| Careers page | Single | Explorer 85, Sage 50 | 85 (85 to 88) | first |
| Program page (Artemis) | Single | Explorer 82, Hero 62 | 82 (78 to 85) | first |
| News release | Confused | Hero 68, Explorer 58 | 58 (55 to 62) | second |
| App store listing | Single | Magician 74, Explorer 55 | 55 (48 to 62) | second |

Explorer: first on 4 of 6, in the top two on 6 of 6. The profile still moved with genre: the
largest change was Magician, 22 on one page and 74 on another.

**Over time** (home page for 1997 and 2001, about page from 2003):

| Date | Page | Label | Top two | Explorer middle (range) | Explorer place |
|---|---|---|---|---|---|
| 1997-06-05 | home page | Single | Sage 72, Explorer 32 | 32 (30 to 56) | second |
| 2001-01-07 | home page | Confused | Creator 58, Hero 48 | 40 (30 to 42) | third |
| 2003-06-17 | about page | Single | Explorer 72, Hero 45 | 72 (72 to 76) | first |
| 2006-01-01 | about page | Single | Explorer 82, Sage 66 | 82 (78 to 88) | first |
| 2010-01-06 | about page | Single | Explorer 78, Sage 62 | 78 (78 to 82) | first |
| 2015-01-03 | about page | Single | Explorer 84, Sage 56 | 84 (82 to 85) | first |
| 2024-01-01 | about page | Single | Explorer 80, Hero 62 | 80 (72 to 82) | first |
| 2026-11-30 | about page | Mixed | Explorer 78, Magician 70 | 78 (72 to 78) | first |

Span covered: 1997 to 2026, 8 points, with a gap from 2016 to 2023. Explorer first at 6 of 8,
second at 1, third at 1.

Read with care: the 1997 and 2001 points are home pages, a different page type from the rest. The
1997 text is a list of what each site section holds ("this is the place to go to find..."), which
reads as a guide (Sage). The 2001 text is mostly one news item about a student robotics contest.
So the early change is at least partly a change of page type, not proof that NASA's voice changed.
The 2003 text is a list of short teasers. The 2006, 2010 and 2015 texts are versions of one page
that share most of their words (word overlap 0.76 to 0.86), so they are close to one text read
three times, not three independent points.

### Nike (published: Hero, on 8 wheels)

**Blend across 5 current pages:**

| Archetype | Mean | Lowest to highest page | Lowest to highest single reading | Mean share |
|---|---|---|---|---|
| Hero | 44.0 | 20 to 75 | 18 to 78 | 16.1% |
| Everyman | 30.8 | 10 to 58 | 10 to 62 | 10.9% |
| Caregiver | 30.8 | 8 to 46 | 4 to 56 | 10.9% |
| Ruler | 29.6 | 8 to 62 | — | 11.6% |
| Creator | 29.4 | 10 to 72 | — | 10.4% |
| Sage | 28.4 | 8 to 72 | — | 11.5% |

Hero leads the average, but five other archetypes sit within 16 points of it, and every one of
them has a page where it scores above 45.

**By genre, fetched 30 November 2026:**

| Page | Label | Top two (middle scores) | Hero middle (range) | Hero place |
|---|---|---|---|---|
| Mission page | Confused | Creator 72, Everyman 58 | 42 (30 to 42) | neither (4th) |
| Careers page | Mixed | Hero 75, Ruler 62 | 75 (64 to 78) | first |
| Home page | Confused | Explorer 42, Hero 35 | 35 (30 to 42) | second |
| App store listing | Confused | Ruler 40, Sage 26 | 20 (18 to 24) | neither (4th) |
| Podcast description | Single | Sage 72, Hero 48 | 48 (45 to 55) | second |

Hero: first on 1 of 5, second on 2, neither on 2. Five pages, five different top archetypes. The
largest change by genre was Sage: 8 on one page, 72 on another. Half of the twelve archetypes moved
by 36 points or more between pages. The home page was a sale page on the fetch date and the app
listing is about shopping features; both scored low on everything, as the scorer is told to do for
plain selling copy.

**Over time** (the "about" or company overview page):

| Date | Label | Top two | Hero middle (range) | Hero place |
|---|---|---|---|---|
| 2002-08-09 | Single | Hero 78, Caregiver 52 | 78 (72 to 78) | first |
| 2006-01-10 | Single | Hero 78, Caregiver 52 | 78 (72 to 80) | first |
| 2010-01-03 | Confused | Creator 66, Ruler 58 | 48 (45 to 52) | third |
| 2013-01-01 | Single | Caregiver 62, Creator 46 | 14 (12 to 18) | fifth |
| 2017-01-15 | Single | Creator 68, Caregiver 50 | 22 (18 to 25) | sixth |
| 2021-01-01 | Mixed | Hero 72, Everyman 66 | 72 (66 to 72) | first |
| 2026-11-30 | Confused | Creator 72, Everyman 58 | 42 (30 to 42) | fourth |

Span covered: 2002 to 2026, 7 points. Hero first at 3 of 7, neither at 4. No usable Nike text was
found before 2002.

Read with care: the 2002 and 2006 texts are the same page with a few words changed (word overlap
0.99), so they are one text, not two. The page address and layout changed four times (nike.com,
nikebiz.com, nikeinc.com, about.nike.com), and the 2013 and 2017 excerpts are short teaser lines
(94 and 98 words) about community programs and sustainability. The fall in Hero in those years
follows what the page was about. The pattern is real in the text collected: the older page spoke
of competition and "the service of human potential", the 2013 and 2017 pages spoke of innovation,
community and sustainability, and 2021 returned to athletes and potential.

### Apple (published: Creator on 7 wheels; Nina: Magician; the book: changes by era)

- **Blend across 5 current pages:** Creator 35.6 (10 to 70 by page), Caregiver 34.2 (22 to 60),
  Everyman 26.6 (8 to 45). No clear leader. Magician averaged 20.0.
- **By genre:** Creator first on 1 of 5 (careers page, 70), second on 2 (news release, product
  page), neither on 2 (home page, app listing). Four of the five pages were labeled Confused.
- **Over time, product-launch news releases:** 1998 iMac: Everyman 55, Rebel 45 (Creator fifth).
  2001 iPod: Creator 78. 2007 iPhone: Magician 68, Rebel 58 (Creator third). 2016 iPhone 7: Creator
  70. 2026: Everyman 42, Creator 38. Span 1998 to 2026, 5 points. Creator first at 2, second at 1,
  neither at 2.
- Apple was the least steady brand: all three readings agreed on the top archetype for only 4 of 9
  texts. On the 2026 news release the Creator score ran from 10 to 52 across readings.
- The 1998 and 2007 readings lean toward the book's "Outlaw early, Magician later" story, but that
  is two press releases.

### Dove (published: Innocent on 9 wheels, the most-agreed brand)

- **Blend across 3 texts:** Caregiver 69.3 (62 to 78), Rebel 55.3 (40 to 74), Everyman 50.7 (45 to
  55). Innocent averaged 7.7 and ranked 9th to 11th of 12 on every text.
- Innocent was neither first nor second on any of the 3.
- All three texts come from Unilever's brand pages, and all are about the Real Beauty and
  self-esteem work. That is purpose copy, which pulls toward Caregiver (protecting girls'
  confidence) and Rebel (challenging beauty standards). No product page, pack copy or advertisement
  was read. Also see the scorer caveat below: in Assignment 4 this scorer never ranked Innocent
  first for any brand.
- Compare Part B: consumers rated Dove as Lover 4.63 and Innocent 4.60.

### How steady were the readings?

| | This run (36 texts) | Assignment 4 (12 texts) |
|---|---|---|
| Same top archetype in all 3 readings | 25 of 36 | 8 of 12 |
| Same label in all 3 readings | 17 of 36 | 5 of 12 |
| Largest score movement between readings, median | 19 points | 22.5 points |
| Largest score movement, maximum | 42 points | 42 points |

By brand, same top archetype in all three readings: NASA 11 of 13, Nike 7 of 11, Apple 4 of 9,
Dove 3 of 3.

A useful check came for free. Two pairs of texts were nearly identical: Nike 2002 and 2006 (word
overlap 0.99) and NASA 2006 and 2010 (0.80). Their middle scores still differed by up to 13 and 16
points on some archetype, though the top archetype and the label stayed the same. So a difference
of about 15 points between two texts is inside the noise of this method.

---

## Part D. The answer, and how far to trust it

### Nike

- **Wheels:** Hero on 8 of 12, unanimous. Nina's board and the book agree. This is one repeated
  example more than eight judgments.
- **Published evidence:** the one consumer test puts Nike's two highest archetypes at Everyman
  4.43 and Hero 4.30, a near tie. Hero is part of how people see Nike. It is not the whole of it,
  and in that sample it was not first.
- **Its own text:** Hero is the largest part of the average blend (44.0, a 16.1% share) but leads
  only 1 of 5 current pages. On the about page over time, Hero led in 2002, 2006 and 2021 and did
  not in 2010, 2013, 2017 and 2026. Counting all 11 scored Nike texts: Hero first on 4, second on
  2, neither on 5.
- **Fair statement:** Nike's writing is a blend in which Hero is the most common strong voice,
  mixed with Creator, Everyman, Caregiver, Ruler and Sage depending on the page. The measured text
  agrees with the wheels about a third of the time on "first".

### NASA

- **Wheels:** Explorer on 1 wheel. Not on Nina's board, not in the book.
- **Published evidence:** none found.
- **Its own text:** Explorer leads the average blend clearly (73.7, a 22.6% share), is first on 4
  of 6 current pages and top two on all 6, and is first on the about page at every point from 2003
  to 2026. Counting all 13 scored NASA texts: Explorer first on 9, second on 3, neither on 1. Hero,
  Sage and Magician are steady second voices (about 43 to 45 each).
- **Fair statement:** NASA's own writing reads as Explorer more consistently than any other brand
  measured here reads as its published archetype. But NASA's job is exploration, and its pages use
  the words "explore", "discovery" and "unknown" to describe that job. The scorer cannot separate
  "writes about exploring" from "has an Explorer voice". This is the topic leakage that
  `docs/consistency-second-axis.md` warns about.

### How far this can be trusted

**(a) Three-reading ranges.** The top archetype changed between readings for 11 of 36 texts, and
the label changed for 19 of 36. Middle scores on near-identical texts differed by up to 16 points.
Treat gaps under about 15 points as ties. That makes NASA's lead (Explorer 73.7 against 45.3)
solid at the brand level and Nike's (Hero 44.0 against 30.8) only a leaning.

**(b) Scorer skew.** In Assignment 4 this scorer put Creator first for 9 of 37 brands and never put
Rebel or Innocent first. In this run the first-place counts over 36 texts were Explorer 10, Hero 7,
Creator 7, Caregiver 4, with Rebel first once (Dove's purpose page) and Innocent never. Mean scores
over all 36 texts were lowest for Jester (6.1), Innocent (6.8) and Lover (8.4). So Dove's "not
Innocent" result may say as much about the scorer as about Dove. Creator showing up in Nike's and
Apple's blends should be discounted somewhat for the same reason. Whether the skew is in the
scorer or in corporate web copy itself cannot be told from these data.

**(c) Copy is one input of five.** The book reads an archetype from the tagline, the visual
language, what the brand refuses to do, how it treats customers, and what it does in a crisis. This
note read short pieces of web copy only. Nike's Hero reputation rests largely on advertising film
and athlete imagery, which were not read. A wheel may be describing those.

**(d) Small samples.** 5 or 6 current pages per brand, 3 for Dove, one excerpt per page, 86 to 150
words each, chosen by one person. One fetch date. A sale-week home page. Time series of 5 to 8
points with changing page addresses and, for NASA, two different page types.

**Also:** genre effects were large (half of Nike's archetypes moved 36 points or more between
pages), which matches the genre warning in the consistency document. Product and program names were
not masked. All of it is one model's reading.

### What can and cannot be said

- Can be said: the wheels agree with each other; the agreement is not independent; the one
  consumer study shows blends; NASA's own text scores as Explorer steadily; Nike's own text scores
  as a blend with Hero the largest part and wide swings by page and year.
- Cannot be said: that the wheels are right or wrong. A brand archetype is an interpretation.
  What can be measured is agreement, between wheels, between consumers, and between a scorer and a
  wheel, and each of those has the limits listed above.

### What would settle it

1. **Several strategists label the same excerpts blind.** Give the 36 masked excerpts in
   `data/excerpts.jsonl` to three or more strategists, Nina among them. Each gives twelve scores or
   a top two without seeing the brand or each other's answers. Their agreement with each other is
   the ceiling for any tool. If they do not agree on Nike's mission page, no scorer can be "right"
   about it.
2. **A deterministic measurement.** A fixed lexicon or a fixed model run with no randomness, so
   that the same text always gives the same numbers. Then differences between pages and years are
   differences in the text, not noise.
3. **Genre-matched sampling.** The same page type for every brand and every year, with several
   excerpts per page, enough to put a range on the brand average.
4. **A topic control.** Score other space agencies and other sportswear companies on the same page
   types. If every space agency reads as Explorer, the score is tracking the subject, not the voice.
5. **The other four inputs.** Taglines and advertising scripts over time (for Nike this is where
   Hero most plausibly lives), then visuals, refusals, and crisis statements.
6. **Consumer ratings that include NASA**, repeating Spangenberg's Study 2 design.
7. **Read the two sources that could not be opened**: Haddad, Hamza and Xara-Brasil (2015) and the
   Young & Rubicam analysis in *The Hero and the Outlaw*.

---

## Every number quoted, and the file it came from

| Number | Where it is quoted | File |
|---|---|---|
| 12 wheels, 177 assignments, 45 from the fashion wheel | Part A | `data/part-a-summary.json` (`wheel_sources`, `wheel_rows`, `wheel_rows_from_fashion_only_wheel_w10`); source `research/expert-mappings/published-wheels.csv` |
| 105 brands on wheels; 78 on one; 27 on two or more; 24 unanimous; 3 split | Part A | `data/part-a-summary.json`; rows in `data/brand-agreement.csv` |
| Dove 9, Nike 8, Rolex 8, Apple 7, Disney 7, Harley-Davidson 5, IKEA 5, TED, M&M's, The North Face 4 | Part A, Summary | `data/part-a-summary.json` (`most_repeated`) |
| NASA on 1 wheel (w03); not on Nina's board or in the book | Summary, Parts A and D | `data/part-a-summary.json` (`focus_brands`) |
| 158 brands in the merged table; 96 on Nina's board; 31 from the book | Files, Part A | `data/brand-agreement.csv`; `data/part-a-summary.json` (`nina_board_brands`, `book_brands`) |
| Wheels vs Nina 45: 40, 3, 2. Wheels vs book 21: 19, 1, 1. Nina vs book 29: 27, 1, 1 | Part A | `data/part-a-summary.json` (`wheels_vs_nina`, `wheels_vs_book`, `nina_vs_book`) |
| 11 general wheels, 55 pairs, closest pair 9 of 12, nine pairs at 6 or more, middle pair 4 | Summary, Part A | `data/part-a-summary.json` (`wheel_overlap`) |
| 10 wheels with groups; 9 share one grouping; label counts (5, 3, 1; 4, 3, 1, 1, 1; 10; seven names) | Part A | `data/part-a-summary.json` (`motivation_partitions`, `motivation_labels_by_triple`); `data/motivation-groupings.csv` |
| Spangenberg: N = 242, 200, 157; 44 of 66 pairs; 12 of 30 tightly defined, 18 flexible; Nike 4.43 and 4.30; Dove 4.63 and 4.60; Apple 5.54 and 4.64 | Summary, Parts B and D | `data/published-evidence.csv` row B1; the dissertation, pages 16 to 24 and Table 4 |
| Aaker: 631 people, 37 brands, 114 traits, 81 retest, 180 confirmation, 92%, .74 to .77, .90 to .95 | Part B | `data/published-evidence.csv` row B2; the article |
| Bechter et al.: 102 students, 3.92 vs 3.74 | Part B | `data/published-evidence.csv` row B3 |
| Xara-Brasil et al.: 537 questionnaires. Eren and Dal: 557 people, alpha 0.97. Roy et al.: about 300K pages, about 650 companies | Part B | `data/published-evidence.csv` rows B4, B5, B7 |
| 12 items: 7 opened, 4 not verified, 1 search with no result | Part B | `data/published-evidence.csv` (`status` column) |
| 36 texts scored; 39 rows; 3 copied 2026 points; 216 calls, all OK, no retries; budget 240 | Summary, Part C | `data/summary.json` (`texts_scored`, `rows_in_readings_jsonl`, `model_calls`); `data/model-calls.jsonl` |
| Excerpts 86 to 150 words; 19 genre texts (6, 5, 5, 3); 17 older texts (7, 6, 4) | Part C | `data/excerpts.jsonl` (`word_count`, `kind`, `brand`) |
| NASA blend: Explorer 73.7 (55 to 85; 48 to 88; 22.6%), Hero 45.3, Sage 45.3, Magician 42.8, Creator 34.7 and their ranges and shares | Summary, Parts C and D | `data/brand-average-profiles.csv`; `data/summary.json` (`brands.NASA.average_profile`) |
| NASA by genre: all scores, ranges, labels, places; first 4 of 6, top two 6 of 6; Magician 22 to 74 | Part C | `data/genre-profiles.csv`; `data/readings.jsonl`; `data/summary.json` (`brands.NASA.by_genre`, `largest_change_across_genres`) |
| NASA over time: 8 points 1997 to 2026, all scores and ranges; first 6, second 1, third 1 | Summary, Part C | `data/timeseries.csv`; `data/summary.json` (`brands.NASA.time`) |
| NASA all 13 texts: first 9, second 3, neither 1 | Part D | `data/summary.json` (`published_place_all_scored_texts`) |
| Nike blend: Hero 44.0 (20 to 75; 18 to 78; 16.1%), Everyman 30.8, Caregiver 30.8, Ruler 29.6, Creator 29.4, Sage 28.4 and ranges | Summary, Parts C and D | `data/brand-average-profiles.csv`; `data/summary.json` (`brands.Nike.average_profile`) |
| Nike by genre: all scores, ranges, labels, places; first 1, second 2, neither 2; five top archetypes; Sage 8 to 72; median change 36 | Summary, Part C | `data/genre-profiles.csv`; `data/summary.json` (`brands.Nike.by_genre`, `distinct_top_archetypes_across_genres`, `largest_change_across_genres`, `median_change_across_genres_over_12`) |
| Nike over time: 7 points 2002 to 2026, all scores and ranges; first 3, neither 4; excerpt lengths 94 and 98 | Summary, Part C | `data/timeseries.csv`; `data/summary.json` (`brands.Nike.time`) |
| Nike all 11 texts: first 4, second 2, neither 5 | Part D | `data/summary.json` (`published_place_all_scored_texts`) |
| Apple: Creator 35.6 (10 to 70), Caregiver 34.2 (22 to 60), Everyman 26.6 (8 to 45), Magician 20.0; genre places 1, 2, 2; four Confused; time series values; Creator range 10 to 52 | Part C | `data/brand-average-profiles.csv`; `data/genre-profiles.csv`; `data/timeseries.csv`; `data/readings.jsonl` |
| Dove: Caregiver 69.3 (62 to 78), Rebel 55.3 (40 to 74), Everyman 50.7 (45 to 55), Innocent 7.7, ranks 9 to 11 | Part C | `data/brand-average-profiles.csv`; `data/summary.json` (`brands.Dove`) |
| Steadiness: 25 of 36 same top, 17 of 36 same label, median 19, maximum 42; by brand 11 of 13, 7 of 11, 4 of 9, 3 of 3 | Parts C and D | `data/summary.json` (`three_reading_stability`, `three_reading_stability_by_brand`); `data/readings-detail.jsonl` |
| Assignment 4: 8 of 12, 5 of 12, median 22.5, maximum 42; Creator first for 9 of 37 brands; Rebel and Innocent never first | Parts C and D | `assignments/04-scale-and-intelligence/runs/analysis.json` (`consistency`, `agreement_with_reference_labels.tool_top_archetype_counts`) |
| Near-identical texts: overlap 0.99, 0.80, 0.76 to 0.86; differences up to 13 and 16 points | Parts C and D | `data/summary.json` (`near_duplicate_texts`) |
| First-place counts over 36 texts: Explorer 10, Hero 7, Creator 7, Caregiver 4, Rebel 1, Innocent 0; mean scores Jester 6.1, Innocent 6.8, Lover 8.4 | Part D | `data/summary.json` (`top_archetype_counts_middle_scores`, `mean_middle_score_by_archetype_all_texts`) |

To rebuild the tables from the saved readings without any model call:
`python3 scripts/part_a_merge.py` and `python3 scripts/analyze.py`.
