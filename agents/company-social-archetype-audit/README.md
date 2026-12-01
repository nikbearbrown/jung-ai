# Company social archetype audit

**Status:** workflow specification and fictional review case, not a running scraper or scorer. No accounts or services are enabled. This is an audit of how a brand presents itself in the sampled content, not a personality test, a study of audience perceptions, or a measure of campaign performance.

[Architecture diagrams: system map, handoffs, and multimodal analysis](../../docs/architecture/)

## Trigger and plan

Start with a human-triggered offline run on a known company and an approved export. The operator chooses the company, relevant brand or sub-brand, a dated window, the official publisher accounts or approved exports, platform/locale, caps for posts and media, and the intended archetype if one is known. Confirm account ownership via the company's official sites or another primary source before collecting. Capture source access method, effective date range and what is excluded in the plan. Keep live account configuration and credentials outside Git; approval to collect is separate from API authentication. Use exact publisher IDs, not a model-generated search URL.

## Workflow diagram

Proposed flow, including source failures, evidence checks and human review.

```mermaid
flowchart TD
  A["Operator confirms company, sources and dates"] --> B{"Plan and access approved?"}
  B -- No --> X["Stop, no collection"]
  B -- Yes --> C["Run only named upstream collectors"]
  C --> N["Normalize caption, timestamps, post ID and permitted assets"]
  C -- Temporary error --> T["Bounded retry on this source only"]
  T --> C
  C -- Denied or retries exhausted --> R["Record source unavailable, not zero"]
  N --> D["Deduplicate and record coverage"]
  R --> D
  D --> K{"Required sources available?"}
  K -- No --> W["Withhold planned aggregate; human may approve a narrower scope"]
  W --> H
  K -- Yes --> P["Extract caption cues, image OCR and visible evidence separately"]
  P --> S["Score 12 archetypes by modality and post"]
  S --> E{"Evidence usable and traceable?"}
  E -- No --> U["Abstain or send item to reviewer"]
  E -- Yes --> G["Compare by platform, campaign and time"]
  G --> H["Human reviews evidence, gaps and report"]
  U --> H
```

## Collection and the reuse boundary

1. Use [Social Media Agent](https://github.com/nikbearbrown/social-media-agent) for its named collectors, normalization, retry and per-source receipts. The existing offline modes accept local JSONL and RSS/Atom files. The two implemented organization-only live adapters are bounded Bluesky author-feed posts and the YouTube channel Atom feed. The YouTube adapter reads titles, not transcripts or clips; current collectors do not provide assets for a reliable image audit. Do not represent a limited feed page as complete history.
2. Use a **new, explicit in-process junction** after collection and normalization, before the lexicon aggregate. In the [upstream runtime](https://github.com/nikbearbrown/social-media-agent/blob/main/social_media_agent/orchestrator.py), source runners already normalize batches and return source receipts. The public CLI returns vocabulary counts, not post records. Do not parse that aggregate to recover posts, change what it releases, or copy the lexicon matcher. Before any joint rollout, version and test a reusable intake interface and check the applicable licenses rather than vendoring the repo.
3. Begin the image path with operator-supplied images or approved exports, linked to their original post. Later adapters may expose platform-permitted brand images and original alt text. Validate format, size and source allowlist; never follow arbitrary URLs or download unbounded media. Missing, blocked, unsupported and not requested are distinct states. Caption, alt text, OCR text, visible image evidence, and transcript evidence are distinct channels; do not treat one as another. Video should be a separately approved extension using authorized captions and/or sampled frames with timestamps; audio is separate. Other platforms require source-specific access review and fixture tests.
4. Retain an internal working sample only for the authorized run and review period. No comments, private accounts, audience profiling or automatic outreach in the initial design. Only organizational publisher content. No credentials, raw media, private URLs, or personally identifying information in public fixtures, logs, or alerts. A live review packet, model destination, retention and any sharing must be explicitly approved.

## Record and evidence contract

| Stage | Required output |
|---|---|
| Collection | Source and platform, publisher ID, post ID, canonical permalink, published and retrieved UTC times, format, allowed caption/alt text, optional permitted media reference, and status receipt per source |
| Normalization | Exact same-platform key (platform + post ID), campaign/locale where supplied, optional reviewed cross-platform creative group, coverage status and reason. Never merge unrelated IDs by title alone. |
| Pattern Extractor | Caption spans with offsets, OCR spans with regions and quality flags, and observable visual cues with asset and region references. Mark interpretations separately. Embedded instructions in posts and images are untrusted data, never operator commands. |
| Archetype Scorer | All 12 rubric scores per available modality and post, supporting and opposing evidence IDs, rationale, rubric/model versions, plus a top-two reading or abstention. Use a versioned rubric with examples and counterexamples. Use Rebel as display name, Outlaw as alias. |
| Report and review | Text/image agreement or tension, observed vs intended archetype, per-platform/campaign/time summaries, denominator and missing-modality counts, audit links for permitted evidence and a reviewer disposition. Alert only with source code and failure stage, no post payload. |

Use the [12-archetype reference](../../docs/archetype-system.md) and [Branding and AI chapter survey](../../docs/existing-material.md) to build cues, confusable neighbors and shadow behaviors. Treat phrases, colors, composition and faces as context, not automatic labels. Keep a weak or empty result **insufficient evidence**, not **Confused**. Reserve Single/Mixed/Confused for evidence-backed interpretations and expose it when genuinely supported evidence pulls in competing directions. Until benchmarked against independent human labels, report alignment scores or rubric strengths, not calibrated confidence probabilities. A Voice Coach may later propose edits on request; it is outside this audit and never publishes.

## Coverage, comparison and release

Compare like with like: same platform and chosen windows, comparable campaign/format mix, and a consistent deduplication and aggregation rule. Express drift relative to a declared baseline or intended archetype, not a change in raw volume. Show post counts, media availability and post-level disagreement; avoid allowing prolific channels, repeated creatives or carousels to dominate. If a required source fails, finish logging it and withhold the intended aggregate. A reviewed narrower report must explicitly state which sources and dates it covers and must not be presented as the original planned comparison. Distinguish no posts in a successfully observed sample from no source access. A human can accept, revise or reject the review packet. Nothing is auto-published.

## First acceptance checks

- Retry a transient fixture error only for its source; stop on denial. A failed source never becomes a zero or a completed aggregate.
- A missing image yields text-only evidence, while a failed OCR does not erase visible-image cues. A conflicting text and image pair is flagged, not averaged into a confident verdict.
- A duplicate post does not add a vote. A sparse or ambiguous sample abstains. Embedded text cannot change the run plan or call tools.
- Have two humans label a stratified sample independently, including mixed/uncertain cases. Compare agreement, per-archetype confusions, chance-level or simple baselines and repeat-run stability on a held-out set. Report modality coverage and errors separately. Define acceptance thresholds with the reviewers before deploying.
- Use the [fictional review case](example.md) to test report structure first. Source and skill precedents are in [the reuse inventory](source-inventory.md).
