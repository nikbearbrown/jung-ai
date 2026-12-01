# Reuse inventory

Reviewed December 2026. This is a source inventory, not a list of installed or runtime-tested integrations.

| Source | Reuse decision |
|---|---|
| [Humanitarians AI Social Media Agent](https://github.com/nikbearbrown/social-media-agent) and its [source inventory](https://github.com/nikbearbrown/social-media-agent/blob/main/docs/source-inventory.md) | Reuse named dispatch, access and format checks, source-specific bounded retry, normalization, receipts and coverage gating. Keep the existing lexicon reporting and restricted public outputs unchanged. |
| [Bear Brown BRANDY](https://github.com/nikbearbrown/bear-brown-tools/blob/main/skills/brand-comms-audit/SKILL.md) | Use its touchpoint observation matrix and observed/inferred/unverifiable distinctions for the evidence packet. Do not import its broad acquisition behavior into the scoped agent. |
| [Bear Brown Hacker News AI Tracker](https://www.bearbrown.co/agents/n8n/hacker-news-ai-tracker) | Useful precedent for an operator trigger, per-source calls and a merge after collection. The catalog has source, not verified runtime. |
| [Branding and AI, chapter 5](https://github.com/nikbearbrown/branding-and-ai/blob/main/chapters/05-brand-archetypes-as-a-system.md) and [Madison](https://github.com/nikbearbrown/madison/blob/main/prompts/_shared/archetypes.md) | Build the shared rubric from motivations, tensions, shadows and direct evidence; examples are contextual rather than ground truth. |
| Hetzner discovery lead: [Anthropic discover-brand](https://github.com/anthropics/knowledge-work-plugins/blob/main/partner-built/brand-voice/skills/discover-brand/SKILL.md) | Source text inspected. Borrow the pattern of selecting and documenting sources before interpretation; do not enable enterprise connectors. |
| Hetzner discovery lead: [Moltis OCR and documents](https://github.com/moltis-org/moltis/blob/main/crates/skills/src/assets/productivity/ocr-and-documents/SKILL.md) | Source text inspected. Use the distinction between direct extraction and OCR as a design pattern. It is a document skill, not a tested social-image classifier. |
| [ScrapeCreators social research](https://github.com/ScrapeCreators/social-media-research-skills) | Public documentation inspected. The evidence-to-brief separation is useful. Do not adopt its hosted collection API, comment mining or audience profiling for this scope. |
| Hetzner discovery leads: Bluesky, RSS, transcript and third-party scraping skills | Catalog matches are discovery only, not endorsements. Prefer the existing official-feed paths; no install, live collection, or use of third-party data access was performed. |

The read-only Hetzner metadata scan covered brand and social research, image and OCR, and collection/feed keywords. Counts overlap and include translations, near-duplicates, and unrelated matches; they are not counts of usable skills. No third-party code was copied.
