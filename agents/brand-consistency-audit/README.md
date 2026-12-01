# Brand consistency audit

**Status:** proposed workflow; no scorer, corpus collection, or peer-brand feature is deployed. See the [visual architecture](../../docs/architecture/#4-brand-consistency).

Jung AI can ask two questions about the same piece without combining their answers. **Archetype** interprets what the content expresses against 12 curated anchors. **Consistency** measures how typical its style is relative to comparable published work. A familiar archetype can still be expressed in an unusual brand voice, and brand-consistent work can express more than one archetype.

## Workflow diagram

This diagram describes the proposed workflow. Text and image measurements, optional peer comparisons, and archetype interpretation remain separate through human review.

```mermaid
flowchart TD
  A["Operator supplies draft or approved post"] --> B["Select brand canon, channel, format, language and era"]
  B --> C["Version approved references and record provenance, permissions and coverage"]
  C --> D["Group duplicates and split by campaign or time for calibration and evaluation"]
  D --> T["Measure text style with a pinned interpretable baseline"]
  D --> I["Measure available image style separately from subject matter"]
  T --> Q{"Enough comparable reference data for this measurement?"}
  I --> Q
  Q -- No --> U["Report insufficient reference data and coverage gaps"]
  Q -- Yes --> F["Report own-brand rank, sample counts, ties and feature deviations"]
  F --> P{"Optional peer comparison requested?"}
  P -- No --> R["Assemble separate findings and supporting evidence"]
  P -- Yes --> K{"Comparable peer and category references available?"}
  K -- No --> U
  K -- Yes --> V["Benchmark peers against category examples with held-out evaluation"]
  V --> N["Report supported peer resemblance or no clear match"]
  N --> R
  U --> R
  B --> H["Interpret archetypes with separate curated anchors and rubric"]
  H --> J["Return archetype evidence and reading, or abstain"]
  J --> R
  R --> E["Human reviews own-brand fit, optional peer result and archetype interpretation"]
```

Missing or unsupported images leave image style unassessed; they do not block a supported text result. A language model may explain measured deviations but cannot change the measurements. Review produces findings, with no automatic rewriting or posting.

## Pipeline

1. **Scope the comparison.** An operator supplies the draft or approved company post, selects the brand canon and comparison channel, format, language and era. Reuse the approved post-level handoff from the [company social audit](../company-social-archetype-audit/) when available. Separate written brand guidelines (intent) from published work (observed behavior).
2. **Build versioned references.** Own canon is the approved set of representative brand material. An optional peer comparison needs both time-scoped organizational peer examples and a comparable category background, not just a list of competitors. Curated archetype anchors are a separate reference type, not labels inherited from a company name. Record provenance, versions, use permissions, coverage and exclusions. Group duplicates and split by campaign or time so near-copies cannot leak into calibration and evaluation.
3. **Measure text and images separately.** Start with a pinned, interpretable text baseline: sentence lengths, punctuation, function words and reader address. Evaluate content-controlled style embeddings against it, rather than treating semantic embeddings as voice. For images, report palette, typography or OCR where supported, treatment, and composition separately from subject matter. Evaluate visual style embeddings as candidates, not as an adopted threshold imported from artwork.
4. **Score without forcing a match.** Report the draft's rank against a held-out comparable set, along with sample counts, ties, coverage, and the most relevant feature deviations. Show insufficient reference data when that rank would be misleading. With split-conformal typicality, the smallest attainable tail score is 1/(n+1); any formal coverage statement depends on the calibration and query examples being exchangeable. Channel or time matching alone does not prove that. For peer comparisons, benchmark against category examples and leave room for **no clear match**; calibrate with held-out lookalikes and absent-brand examples rather than copying a universal cutoff.
5. **Interpret and review.** The archetype reader can use exemplars as evidence but should retain its own rubric, evidence and abstention criteria. A language model may explain measured deviations, not change measured scores or optimize text to imitate another brand. Report own-brand fit, optional peer comparison, and archetype interpretation separately. No automatic rewriting, posting, personal comparisons, or inference of authorship from resemblance.

## First evaluation

| Check | What would pass |
|---|---|
| Same topic, different voice | A shared product category alone does not outrank evidence of comparable voice in controlled examples. |
| Same visual subject, different treatment | The image report keeps subject similarity separate from palette, lighting and composition. |
| Small, stale or wrong-channel canon | A tiny or mismatched corpus produces a coverage warning or abstention, not precise-looking scores. |
| None of the named peers | Generic category copy and held-out non-peer examples can return no clear match. |
| Evidence stability | Repeating fixed scorer inputs with pinned preprocessing gives the same measured output; explanatory text is evaluated separately. |
| Human validation | Independent judges compare style triplets and archetype readings; measure agreement separately and report disagreements by channel and modality. |

**Build order:** own-brand text baseline and held-out evaluation first; add image features next. Treat peer comparison and shared anchor-distance scoring as proposals to validate, not changes to the existing pasted-copy workflow. Before sourcing any live corpus, confirm permissions, retention and intended use. No live sources or third-party services are configured here.

Research precedents: [Roy et al. on web brand consistency](https://arxiv.org/abs/2011.09754), [Wegmann et al. on style versus topic](https://aclanthology.org/2022.repl4nlp-1.26/), [Somepalli et al. on visual style similarity](https://arxiv.org/abs/2404.01292), and [Angelopoulos and Bates on conformal prediction](https://arxiv.org/abs/2107.07511). These motivate the proposed design; none validates Jung AI.
