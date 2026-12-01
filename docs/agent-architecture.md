# Jung AI: the three-agent design (Madison framework)

**Visual reference:** [Current architecture diagrams](architecture/). This page preserves the earlier Madison design; it is not a deployment description.

Recorded 30 November 2026 from Nik Bear Brown's description of the project. This is a second
account of Jung AI, separate from the strategy board. Where the two differ, the differences are
listed at the bottom.

**Decided 30 November 2026 (Nik Bear Brown): Jung AI scores all 12 archetypes.** The Rebel-first
focus below is how the design began, not the plan. The other differences are still open.

## What Jung AI does

Jung AI quantifies brand personality using Carl Jung's 12 archetypes (Hero, Sage, Explorer, Rebel,
Magician, Everyman, Lover, Jester, Caregiver, Creator, Ruler, Innocent) instead of standard
positive/negative sentiment analysis.

## Where the design began: the Rebel archetype

Superseded: Jung AI now scores all 12. The tool's initial design scored content for the Rebel archetype (for example Harley-Davidson,
Virgin Atlantic, Liquid Death). The aim is AI-generated copy that sounds authentically
anti-establishment without drifting into sounding corporate or overly juvenile.

## Three agents

```mermaid
flowchart LR
  C[Copy] --> P[1. Pattern Extractor]
  P -- linguistic markers --> S[2. Archetype / Rebel Scorer]
  S -- alignment score, 0 to 100 --> V[3. Voice Coach]
  V --> O[Flags off-brand lines and<br/>suggests line-by-line rewrites]
```

| Agent | Job |
|---|---|
| **Pattern Extractor** | Scans copy for the linguistic markers of an archetype, such as challenge framing and anti-authority positioning, instead of relying on keywords alone. |
| **Archetype / Rebel Scorer** | A weighted scoring model, calibrated against historical campaign performance, that outputs an alignment score from 0 to 100. |
| **Voice Coach** | An editorial agent that flags off-brand copy and suggests concrete line-by-line rewrites while maintaining brand safety. |

## Where this differs from the strategy board

| Question | Strategy board (product requirements) | This description |
|---|---|---|
| How many archetypes are scored? | All 12, on every run | Rebel first |
| | **Decided: all 12** | |
| What does the score look like? | Top two archetypes with confidence, plus a Single, Mixed or Confused label | One alignment score from 0 to 100 |
| Does it rewrite copy? | No. Rewriting copy to fit an archetype is out of scope for v2 | Yes. The Voice Coach suggests line-by-line rewrites |
| What is it calibrated against? | Agreement with expert brand strategists (target to be set) | Historical campaign performance |
| How is it built? | One n8n workflow calling a language model (v1) | Three agents in the Madison framework |

With all 12 scored, the Scorer produces twelve alignment scores, one per archetype, and the top two
plus the Single, Mixed or Confused label can be read from them. Still open: whether the product
rewrites copy (Voice Coach) or only flags it, what the scores are calibrated against, and whether
the build is one workflow or three agents.
