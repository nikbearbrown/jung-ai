# Pasted-copy scorer

**Status:** documentation for a reported local n8n prototype; no workflow export or scoring prompt is checked in and this entry does not verify a run.

## Workflow diagram

The diagram records the reported prototype path; its payloads and failure behavior have not been verified.

```mermaid
flowchart LR
  I["Operator submits copy"] --> W["n8n webhook"]
  W --> S["Model scores all 12 archetypes"]
  S --> R["Return scored response"]
  S --> L["Existing prototype Slack result"]
```

- **Trigger:** intentional copy submission to the local webhook. This is not the company collection workflow.
- **Input:** pasted brand copy. The source requirements also describe personal or organizational mode, copy type, and an optional intended archetype for the future product.
- **Output:** a result for each archetype in the scoring stage, with top two, confidence indicator and Single, Mixed or Confused in the product result. Exact existing payload and threshold behavior are not verified.
- **Controls to document before another deployment:** request authentication and input limits; structured output validation; citation of exact submitted phrases; retention and Slack destination. Do not pass content to Slack unless that destination and use are approved. Do not derive personal traits or treat an uncalibrated score as a probability.
- **Build assets still needed:** authorized, sanitized n8n export, model prompt and reference rubric, output schema and successful and failure fixtures. Preserve the existing [product requirements](../../docs/product-requirements.md), [archetype reference](../../docs/archetype-system.md) and [architecture notes](../../docs/agent-architecture.md).
