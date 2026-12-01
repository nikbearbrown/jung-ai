# Jung AI: the wireframes

Described 30 November 2026 from the
[Figma design file](https://www.figma.com/design/gmytMhNBbjvZeTWoklmK33/JungAI-%E2%80%93-Design).
Fifteen frames: five site pages, three quiz screens, six tool screens and one phone layout.
Square brackets mark placeholders that are still placeholders in the design.

## How the screens connect

```mermaid
flowchart TD
  HOME[Site: Home] --> WHAT[Site: What's an Archetype?]
  HOME --> TWELVE[Site: The 12 Archetypes]
  HOME --> MAYA[Site: Maya's Story]
  HOME --> HOW[Site: How It Works]
  HOME -- Find your archetype --> Q1
  HOME -- Try JungAI --> T1

  subgraph Quiz
    Q1[1 Start] --> Q2[2 Question, x5] --> Q3[3 Result]
  end
  subgraph Tool
    T1[1 Paste copy] --> T2[2 Analyzing]
    T2 --> T3A[3a Single result]
    T2 --> T3B[3b Mixed result]
    T3A --> REF[Archetype reference]
    T3B --> REF
  end
  Q3 -- Test your copy against it --> T1
  TWELVE --> REF
```

## Site pages

Shared navigation: Home, What's an Archetype?, Archetypes, Maya's Story, How It Works, Find your
archetype, Sample result, and a **Try JungAI** button. Shared footer: "Archetype detection for brand
copy," a [Humanitarians AI / Northeastern credit], and Explore, Tool and About link columns.

### Home

1. Hero. Headline "Know who your brand sounds like." Subhead: a fast, objective way to see whether
   your copy, human or AI, expresses the archetype you've chosen. Buttons: Try JungAI, Find your
   archetype, Explore the archetypes. A video slot, "What is an archetype? 1:30," captions on, no
   autoplay, with a transcript link.
2. "Three steps to a clearer brand voice." Paste your copy; see your top two archetypes; check it
   against your intent.
3. "Twelve archetypes. Which lead in your copy?" A grid of all 12 with their mottos.

### What's an Archetype?

1. "Archetypes are the oldest branding tool in the world."
2. "Carl Jung built the framework. Brands borrowed it." With an [illustration: Jung and the
   collective unconscious].
3. "Every culture tells the same stories." Three cards: the hero, the sage, the rebel.
4. "Brands that use archetypes win on three levels." Emotional connection, instant recognition,
   trust and credibility.
5. "You've met these brands, and their archetypes." Four examples and a link to all 12.
6. "AI writes more brand copy every day, and it drifts." With a Try JungAI button and the Mark and
   Pearson credit.

### The 12 Archetypes

1. Intro, with a note to [add one line on the Jung, Mark and Pearson lineage].
2. A filter, "Group by motivation": All, Independence, Mastery, Belonging, Stability. Then the 12
   cards, each with its core motivation.
3. "Single, Mixed or Confused," the three labels, and a Find yours button.

### Maya's Story

The customer journey as a long-form page. See [customer-story.md](customer-story.md).

### How It Works

1. "From copy to archetype," four steps: you paste copy; it's scored against all 12 (a language
   model compares your copy with reference data for each archetype; the reference data is the
   product, the model can change); you get the top two; you compare it to your intent.
2. Two cards. **What JungAI is:** an archetype detector for brand copy; it tells you who your copy
   sounds like, human or AI. **What it isn't:** not a sentiment tool, not a style checker and not a
   copy rewriter. Archetypes are interpretive, so treat a result as evidence, not a verdict.
3. "What happens to your copy." [Privacy: is pasted text saved? Decide with developer help before
   launch.]
4. Questions: what do Single, Mixed and Confused mean; how much copy do I need; how accurate is it;
   who made JungAI.

## Quiz screens

### 1 Start

"Find your archetype. Five quick questions, about 2 minutes. You'll get your top two archetypes,
then you can test your copy against them." A **Whose brand?** choice: Me (personal brand) or My
organization. The questions are worded for the choice; the scoring is the same for both. A note
beside the Start button: it describes how you see your brand; it's not a personality test.

### 2 Question

"Question 2 of 5 · Me (personal brand)," with a progress bar. Example: "My LinkedIn headline would
include…" and twelve answer options, one per archetype, such as "Expert, Strategist, Analyst,"
"Leader, Executive, Director," "Pioneer, Adventurer, Curious," "Disruptor, Challenger,
Revolutionary." Answers are shown in random order, without archetype names. A side panel shows the
organization wording for the same question ("Our tagline would include words like…").

### 3 Result

A label (Single in the example), the top archetype (Explorer, 3 of 5 answers) and the second (Sage,
1 of 5 answers), a legend for the three labels, and three buttons: Test your copy against Explorer,
Retake the quiz, Explore the archetypes.

## Tool screens

### 1 Paste copy

"What archetype does your copy express?" Fields, in order:

- Whose brand? Me or My organization (filled in from the quiz if you took it)
- What are you testing? Copy, with Images, Visual identity, and Video and sound shown as Planned
- Name: your name, or your company or product
- What kind of copy is it? (LinkedIn About section, website, ad, and so on, by track)
- Paste your copy, with a character counter against the limit [to be set]
- Which archetype do you intend? Optional; "Not sure? Take the quiz"

Button: Analyze my copy. Note: personal copy isn't saved. A side panel, "What to paste," asks for
real, published copy, warns that very short copy may not carry enough signal, and offers "Try a
sample (Maya's copy)."

### 2 Analyzing

"Reading your copy against all 12 archetypes." A progress bar, an [expected wait time], and a link
to cancel and edit the copy.

### 3a Single result

The label, the top archetype with a confidence bar, the second archetype with its own bar, then
"The phrases behind each archetype": the pasted copy with signal phrases marked A or B. Each phrase
carries a letter tag and a different underline, so meaning never depends on color (WCAG 1.4.1).
Then "Compared with what you intended" (shown only when an intended archetype was chosen), with a
Match badge. Buttons: Analyze more copy, See a Mixed result, Copy results.

### 3b Mixed result

"Your copy is pulling in two directions, so readers may get two different impressions of the brand."
Two archetypes side by side (Magician and Jester in the example), each with confidence and the
phrases pointing to it. "Compared with what you intended" shows which of the two matches. Buttons:
Revise and re-test, See a Single result, Copy results.

### Archetype reference

A list of all 12 on the left. For the selected archetype: core motivation, motto and example brands
from the Archetype System; a "Sounds like / doesn't sound like" pair of example lines; and
personal-brand examples [placeholder, to be written]. Real people are never labeled with archetypes.

### Results on phone

The Single result at phone width: the result card first, "The words that point to it," then Why,
Compared with your intent, and What Single, Mixed and Confused mean as collapsed sections.

## Not designed yet

- A Confused result screen. The label appears in the legends, but only Single and Mixed have screens.
- The "Sample result" page linked from the navigation.
- Screens for image, visual identity, and video and sound inputs (Phases 2 to 4).

The strategy board also holds three lorem-ipsum page templates. The board labels them student
reference only, not Jung AI screens.
