# Jung AI agents

Each runnable or proposed workflow has its own lowercase, kebab-case folder. Put the trigger, owner, workflow diagram, input and output contracts, failure behavior, and implementation evidence in that folder. A design, prompt, or reported prototype is not a verified deployment.

| Workflow | What it does | State |
|---|---|---|
| [Company social archetype audit](company-social-archetype-audit/) | Collects approved company posts and separately analyzes caption, image text and visual cues | Designed, not implemented |
| [Brand consistency audit](brand-consistency-audit/) | Benchmarks voice and visual style against approved published references, separately from archetype interpretation | Designed, not implemented |
| [Pasted-copy scorer](pasted-copy-scorer/) | Scores one submitted draft against all 12 archetypes | Local n8n prototype reported; export not in this repo |

## Workflow diagram requirement

Every agent README must include a **Workflow diagram** section with an inline Mermaid flowchart that renders on GitHub. Keep it beside the workflow specification and update both when behavior changes.

Show the trigger and inputs, processing stages and handoffs, decisions and failure or abstention paths where known, and outputs or human review. Clearly label proposed, reported and verified behavior; do not invent implementation details to fill gaps. A link to a shared architecture diagram supplements the agent's own diagram.

- [Company social archetype audit workflow](company-social-archetype-audit/#workflow-diagram)
- [Brand consistency audit workflow](brand-consistency-audit/#workflow-diagram)
- [Pasted-copy scorer workflow](pasted-copy-scorer/#workflow-diagram)

Shared definitions live in [the archetype system](../docs/archetype-system.md). Keep the feed collection implementation upstream in [Social Media Agent](https://github.com/nikbearbrown/social-media-agent) and keep archetype scoring here.
