# Jung AI: fact sheet

Plain-text version. One column, no tables, no images, so any parser or screen reader can take it in
order. Every line comes from the project documents in `docs/`. Dated 30 November 2026.

JUNG AI
Archetype detection for brand copy
Project page: https://www.humanitarians.ai/jung-ai

## Summary

Jung AI reads a piece of brand copy and tells you which of the 12 Jungian brand archetypes it
sounds like, how sure it is, and whether the personality is single, mixed or confused.

Key thought: Know who your brand sounds like.

## Keywords

Brand archetypes. Brand voice. Brand copy. Archetype detection. AI-generated copy. Personality
drift. Personal brand. LinkedIn About section. Brand managers. Agency creative teams. Content teams.

## What works today (version 1)

- An automation workflow (n8n) receives brand copy through a webhook.
- A large language model scores the copy against all 12 archetypes.
- The workflow returns the top archetype, the second archetype, confidence levels, and a Single,
  Mixed or Confused label.
- Results post to Slack and return as data to the sender.
- It runs locally and is tested through PowerShell and Slack. There is no user interface yet.

## Designed, not built (version 2)

- A web interface that starts with the Find your archetype quiz: five questions, one at a time,
  ending in the top two archetypes.
- The copy test: paste, analyzing, result, and a Mixed result shown side by side.
- Every quiz and copy test starts with one question: Whose brand? Me, or My organization.
- Out of scope for version 2: user accounts and saved history, languages other than English,
  rewriting copy to fit an archetype, and image, visual identity, video and sound inputs.

## The three labels

- Single: one archetype clearly leads.
- Mixed: two archetypes share the lead.
- Confused: no archetype leads.

## Who it is for

- Organizations: brand managers, agency creative teams, content teams using AI.
- People: students, job seekers, freelancers, consultants and executives.

## Roadmap

- Phase 1: copy, plus the Find your archetype quiz, for personal and organizational brands.
- Phase 2: images.
- Phase 3: visual identity: logo, colors, typefaces, layout, iconography.
- Phase 4: video and sound, including music.

## Open questions

- Accuracy is not measured. The measures are agreement with expert brand strategists and
  consistent results when the same copy is run again. The targets are to be set.
- Archetypes are interpretive and experts do not always agree, so the scoring needs calibration
  against human judgment.
- Language models can return different results for the same input.
- Very short copy may not carry enough signal for a confident result.
- Whether pasted text is saved is undecided. Personal copy is not saved by default.
- The name needs a trademark attorney's review before any filing.
- Copy is one input of five when reading a brand's archetype.
- Larger enterprise tools could add an archetype layer.

## What it is not

Not a sentiment tool, a style checker, a copy rewriter or a personality test. A result is evidence,
not a verdict.

## Who made it

Jung AI is a Humanitarians AI marketing project. Nina wrote the strategy and drew the wireframes.
Nik Bear Brown leads the project. Jung AI is the first module of BrandMythos.ai. It is
model-neutral: the scoring prompt and the reference data are the product.

## Credit

The twelve brand archetypes follow Margaret Mark and Carol Pearson, The Hero and the Outlaw (2001).
They call the Rebel the Outlaw.
