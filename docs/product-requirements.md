# Jung AI: product requirements

Transcribed 30 November 2026 from "JungAI — Product Requirements Document" on the
[strategy board](https://www.figma.com/board/RY89tM2pliYBTmZgUCv8rc/JungAI-%E2%80%93-Brand-Archetype-System).
Wording follows the board closely.

**Archetype detection for brand copy**

## The problem

Brands invest heavily in defining a personality: Hero, Sage, Rebel. But the copy they publish, more
and more of it written by AI, drifts away from that personality. Existing tools measure sentiment
(positive, negative, neutral) or enforce style rules (terminology, tone, grammar). None of them tell
a brand team who their copy sounds like, or warn them when the personality splits.

## The solution

Jung AI scores any piece of brand copy against all 12 Jungian archetypes. It returns the top two
archetypes with confidence levels and labels the result:

- **Single:** one archetype clearly leads
- **Mixed:** two archetypes share the lead
- **Confused:** no archetype leads, and the personality is fractured

## Who it is for

Jung AI works for both organizational and personal brands.

- **Brand managers** protecting a defined archetype across channels
- **Agency creative teams** checking work before it goes to the client
- **Content teams using AI** who need to catch personality drift in generated copy
- **Students and job seekers** polishing a LinkedIn profile, résumé or portfolio
- **Freelancers, consultants and executives** building a personal brand
- **Students and educators** learning brand archetypes through real examples

## Personal and organizational brands

Every quiz and copy test starts with one question: **Whose brand?** The choices are Me (personal
brand) or My organization. The answer changes the wording, the copy types and the examples. The 12
archetypes, the scoring and the result format stay the same.

- **Personal copy types:** LinkedIn headline and About section, résumé summary, portfolio bio, cover
  letter, social media
- **Organizational copy types:** website, ads, social posts, mission statement, email
- **Privacy:** personal copy is not saved by default
- **Wording:** results describe how the writing presents a person, not who they are. Jung AI is not
  a personality test.

## What exists today

Guardrail tools check copy against style rules. Archetype finders help a brand choose an archetype
once. DIY classifiers return a single label on request. Nothing scores copy against all 12 with
confidence, flags mixed and confused results, and runs continuously in a workflow. For personal
brands, quizzes ask people who they think they are, profile graders check whether recruiters can
find them, and AI writers produce posts for them. None reads a person's own LinkedIn, résumé or bio
and shows which archetype it actually expresses. See [competitive-analysis.md](competitive-analysis.md).

## How it works today (v1)

- An automation workflow (n8n) receives brand copy through a webhook
- A large language model scores the copy against all 12 archetypes
- The workflow returns the top archetype, second archetype, confidence levels, and a Single, Mixed
  or Confused label
- Results post to Slack and return as data to the sender
- Runs locally and is tested through PowerShell and Slack, with no user interface yet

## What we are building next (v2)

A simple web interface that starts with the Find your archetype quiz:

- **Quiz start:** whose brand? Me or My organization
- **Quiz questions:** five questions, one at a time, worded for the chosen track
- **Quiz result:** the top two archetypes, with a button to test copy against them

Then the copy test:

- **Paste:** the user chooses whose brand, picks a copy type, and pastes the copy. Images, visual
  identity, and video and sound appear but are marked Planned
- **Analyzing:** a short wait state while Jung AI scores the copy
- **Result:** the top archetype, confidence, and what it means
- **Mixed result:** two competing archetypes, shown side by side

## Requirements

### Must have

- Paste up to a set character limit (to be set)
- Score against all 12 archetypes on every run
- Show top two archetypes with confidence
- Show the Single, Mixed or Confused label with a plain-language explanation
- Meet WCAG accessibility standards: contrast, keyboard navigation, screen-reader labels
- Whose brand? choice on the quiz and the Paste screen, with track-specific wording and copy types
- Find your archetype quiz: five questions, personal and organizational wording, shared scoring, top
  two results, and a handoff to the Paste screen
- Personal copy not saved by default

### Should have

- Show which phrases signaled each archetype
- Compare results against the brand's intended archetype
- Example brands for each archetype, from the Archetype System

### Later

- Batch analysis of many posts at once
- Archetype tracking over time
- Integrations with the tools brand teams already use

## Roadmap

- **Phase 1:** copy, plus the Find your archetype quiz, for personal and organizational brands
- **Phase 2:** images: photos, illustrations, infographics, and, for personal brands, headshots and
  portfolio images
- **Phase 3:** visual identity: logo, colors, typefaces, layout, iconography
- **Phase 4:** video and sound, including music

Every input returns the same result format: top two archetypes, confidence, the Single, Mixed or
Confused label, and the evidence behind it.

## Model approach

Jung AI is model-neutral. The scoring prompt and reference data are the product; the language model
underneath can change as better models arrive.

## Success measures

- Agreement between Jung AI's results and expert brand strategists' judgments (target to be set)
- Consistent results when the same copy is run more than once (target to be set)
- Users can understand a result without outside explanation

## Out of scope for v2

- User accounts and saved history
- Languages other than English
- Rewriting copy to fit an archetype
- Image, visual identity, video and sound inputs (Phases 2 to 4)

## Risks and open questions

- Archetypes are interpretive, and experts don't always agree, so the scoring needs calibration
  against human judgment
- Language models can return different results for the same input
- Very short copy may not carry enough signal for a confident result
- Larger enterprise tools could add an archetype layer
- Name clearance: trademark attorney review before filing
- Analyzing someone's own writing feels personal, so results must describe the writing, not the person

## The bigger vision

Jung AI is the first working module of BrandMythos.ai, a brand worldbuilding platform with the
Archetype Forge, Lore Scroll, Voice Coach, Relic Builder and Market Realms. Jung AI detects a
brand's personality. BrandMythos helps a brand build the world that personality lives in.
