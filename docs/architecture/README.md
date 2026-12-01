# Jung AI architecture at a glance

These diagrams distinguish the **reported local copy prototype**, the **existing upstream collection components**, and the **proposed Jung AI company audit**. The company audit is a design, not a deployed scraper or scorer.

## 1. System map

![Two tracks: the local pasted-copy prototype; and the proposed company social audit, from approved company posts to shared collection, Jung AI analysis and human review.](01-system-map.svg)

The existing Social Media Agent keeps its lexicon report. Jung AI needs a proposed internal **post-level handoff before aggregation**, rather than a new set of scrapers or access to the public lexicon report.

## 2. Agent handoffs

![The operator approves the plan. Collectors return native items and receipts. Normalization feeds the existing lexicon report and a proposed Jung AI branch: evidence extraction, scoring, report building and human review.](02-agent-handoffs.svg)

The **Pattern Extractor** records evidence. The **Scorer** applies the rubric and can abstain. The **Report Builder** assembles the evidence and coverage. A **human reviewer** decides whether to share. Temporary errors retry only the affected source; a required source that stays unavailable blocks the planned comparison.

## 3. Text and image analysis

![The same rubric is used for caption-only, image-only and paired readings. The packet preserves evidence and coverage; missing images are marked unassessed.](03-multimodal-analysis.svg)

The paired reading looks at what the two media communicate together. For example, a playful image can make a serious caption read as deliberate humor. Preserve the separate readings and use the approved account identity for provenance, not as a substitute for scoring the content.

## 4. Brand consistency

![Approved content and reference sets feed separate paths for measured corpus similarity and archetype interpretation; the reviewer sees two results, not a blended score.](04-brand-consistency.svg)

Compare a piece with the brand’s own published canon, or optionally with peer brands and a category baseline. Keep these measurements separate from archetype interpretation. [Brand consistency audit specification](../../agents/brand-consistency-audit/).

## 5. Tested assignment workflow

![The saved local text pipeline: three collection sources, cleaned excerpts, text scoring, checked handoffs and reports.](05-tested-assignment-workflow.svg)

This is the implementation documented in [Assignment 3](../../assignments/03-data-pipeline/) and [Assignment 4](../../assignments/04-scale-and-intelligence/), not the reported original prototype or the proposed company audit. Passing the JSON contract measures output structure, not correctness of the archetype reading.

## Details and diagram sources

- [Company social archetype audit](../../agents/company-social-archetype-audit/)
- [Pasted-copy scorer](../../agents/pasted-copy-scorer/)
- [Earlier Madison three-agent design](../agent-architecture.md)
- [SVG generator](make_diagrams.py). Regenerate from the repository root with `python3 docs/architecture/make_diagrams.py`.
