# Rebuild the Jung AI boards on your own Figma

**In short:** install one thing (the Figma plugin for Claude Code), sign in to Figma once, clone this
repo, then paste one prompt per board. Each prompt tells Claude to read a folder of this repo and
build a FigJam board from it on your own Figma account. There are sixteen prompts in
[`prompts/`](prompts/).

**Tested once.** On 1 December 2026 the Assignment 2 prompt was run as written in Claude Code on
Nik Bear Brown's account. It built [this board](https://www.figma.com/board/rdqqKOV0p8QZ0XesNVKxDB):
seven sections of editable text, 16 tables and all four diagrams, in about 22 minutes. The other
fifteen prompts have not been run, and no prompt with graphics has been run, so placing SVG and PNG
files is still untested. What that run taught is in [What the test run found](#what-the-test-run-found).
The older boards on that account ([list](../FIGMA-BOARDS.md)) were built a different way, by a
script in the browser, and hold pictures of pages in place of editable text.

## What you need

| You need | Why | Cost |
|---|---|---|
| A Figma account | The boards are made in your account | The free Starter plan works for FigJam boards. See the limits below |
| [Claude Code](https://claude.com/claude-code) | It reads the repo and drives Figma | Needs a Claude plan |
| The Figma plugin for Claude Code | It holds the Figma connector and the skills that teach Claude how to use it | Free |
| Git, and a clone of this repo | The prompts read files from the clone | Free |

You do **not** need the Figma desktop app, a Figma API token, Python, n8n or pandoc. The charts and
screenshots are already in the repo as SVG and PNG files.

### Do I need to download any skills?

No, not one by one. Installing the Figma plugin brings the skills with it. The ones these boards use:

| Skill | What it does here |
|---|---|
| `figma-create-new-file` | Makes the new FigJam file |
| `figma-use` | Writes to the Figma canvas |
| `figma-use-figjam` | Sections, text, tables, sticky notes and connectors on a FigJam board |
| `figma-generate-diagram` | Turns the Mermaid diagrams in the write-ups into editable FigJam diagrams |

Claude loads them itself when a prompt needs them. The plugin also ships skills these boards do not
use (design to code, Code Connect, Slides, motion, shaders, SwiftUI); ignore those. Nothing from
other repos, such as Figma to Godot, is needed.

## Set up, once

1. Install the plugin:

   ```bash
   claude plugin install figma@claude-plugins-official
   ```

2. Clone the repo and open Claude Code in it:

   ```bash
   git clone https://github.com/nikbearbrown/jung-ai.git
   ```

   ```bash
   cd jung-ai && claude
   ```

3. In Claude Code, type `/mcp`, choose **plugin:figma:figma**, and sign in. A browser window opens;
   approve access and come back. If you also see an entry called **claude.ai Figma**, that is a
   separate connector from your Claude account with its own sign-in. Sign in to one of them and
   tell Claude which one to use; in the test, Claude reached for the one that was not signed in
   and stopped.
4. Check it worked. Paste: `Use the Figma MCP whoami tool and tell me which account and plans I have.`
   You should see your own Figma email.

Using Cursor, VS Code or another client instead? Add the server `https://mcp.figma.com/mcp` and
follow [Figma's guide](https://developers.figma.com/docs/figma-mcp-server/). The prompts are plain
text and should work, but the skills arrive differently in each client.

## Build the boards

One board at a time works best. Open a prompt in [`prompts/`](prompts/), copy the box, paste it into
Claude Code, and wait for the board link. Start with a small one, such as
[`prompts/05-conductor-brief.md`](prompts/05-conductor-brief.md) (text only) or
[`prompts/02-project-plan.md`](prompts/02-project-plan.md) (text and four diagrams).

| Board | Prompt | Diagrams | Graphics |
|---|---|---|---|
| Blend and over-time visualizations | [`00-visualizations.md`](prompts/00-visualizations.md) | 0 | 40 |
| Architecture and agents | [`00b-architecture-and-agents.md`](prompts/00b-architecture-and-agents.md) | 3 | 5 |
| A1 Foundation Setup | [`01-foundation-setup.md`](prompts/01-foundation-setup.md) | 2 | 0 |
| A2 Project Plan | [`02-project-plan.md`](prompts/02-project-plan.md) | 4 | 0 |
| A3 Data Pipeline | [`03-data-pipeline.md`](prompts/03-data-pipeline.md) | 1 | 0 |
| A4 Scale and Intelligence | [`04-scale-and-intelligence.md`](prompts/04-scale-and-intelligence.md) | 2 | 12 |
| A5 Conductor Brief | [`05-conductor-brief.md`](prompts/05-conductor-brief.md) | 0 | 0 |
| A6A Wrap Your Tool | [`06a-wrap-your-tool.md`](prompts/06a-wrap-your-tool.md) | 0 | 6 |
| A6B Build the Recipe | [`06b-build-the-recipe.md`](prompts/06b-build-the-recipe.md) | 0 | 4 |
| Midterm Pitch Deck | [`midterm-pitch-deck.md`](prompts/midterm-pitch-deck.md) | 0 | 2 |
| A7 Brand Strategy and Naming | [`07-brand-strategy-and-naming.md`](prompts/07-brand-strategy-and-naming.md) | 1 | 0 |
| A8 Visual Identity and Wireframes | [`08-visual-identity-and-wireframes.md`](prompts/08-visual-identity-and-wireframes.md) | 1 | 21 |
| A9 Digital Presence | [`09-digital-presence.md`](prompts/09-digital-presence.md) | 0 | 26 |
| A10 Brand Storytelling | [`10-brand-storytelling.md`](prompts/10-brand-storytelling.md) | 0 | 4 |
| A11 Make It Yours | [`11-make-it-yours.md`](prompts/11-make-it-yours.md) | 0 | 20 |
| Final Portfolio Presentation | [`final-portfolio-presentation.md`](prompts/final-portfolio-presentation.md) | 0 | 10 |

To build them all in one sitting, paste this instead:

```text
Read figma/README.md. Then build the boards in figma/prompts/ one at a time, in the order of the
table in that README. For each one, follow the prompt in its file exactly. After each board, give me
its link and what you could not place, and wait for me to say "next".
```

## What the test run found

- **It works, and it is slow.** One board of text and four diagrams took about 22 minutes and 54
  steps. Boards with many graphics will take longer. It uses a fair amount of a Claude plan; build
  one or two boards in a sitting, not sixteen.
- **Two Figma entries can exist.** See step 3 of the setup.
- **The sign-in does not last.** In testing on 1 and 2 December 2026 it lapsed within a day, and
  once within minutes while two Claude Code sessions were using Figma at the same time. Use one
  session at a time, and expect to sign in again at the start of a sitting. If Claude says the
  Figma token expired, type `/mcp`, sign in again, and tell it to carry on.
- **Start Claude Code inside the repo folder.** A run started from another folder could not find
  the files and had to go looking for the repo.
- **Two plans means a question.** If your account has more than one Figma plan (for example a
  personal one and a school one), Claude asks which to use. Answer with the plan name.
- **A new board could be opened by link without logging in.** That is how the test board behaved on
  a student plan. If you want it private, change it under Share in Figma.
- **Diagrams land loose and tall.** Each diagram arrives at the top level of the board, and Claude
  then moves it into its section. A top-to-bottom flowchart can be very tall, so one section on the
  test board is far taller than the rest.
- **Sections came out unnamed** and one image linked from the write-up was left out. The prompts now
  ask for section names and for linked images to be placed.

## Rules for every board

Each prompt sends Claude here first.

1. **Add nothing.** Use only what is in the repo. No new numbers, quotes, users, test results or
   brand claims. Keep wording and numbers as written.
2. **Keep the labels.** Anything marked `NOT DONE: needs a person`, "illustrative", "proposed" or
   "not tested" keeps that mark on the board, next to the thing it describes.
3. **Text stays text.** Put write-ups in as editable text and tables, not as pictures of text.
4. **Do not change the repo.** Read files; do not edit, commit or push.
5. **One board per prompt, one new file.** Do not write into a file that already exists unless told
   to.
6. **Leave sharing alone.** Do not change who can see the board. The owner decides that.
7. **Say what is missing.** End with the board link and a plain list of anything skipped, cut short
   or placed as an image when it should have been editable.

## Limits worth knowing

These come from Figma's own notes shipped with the plugin (version 2.2.120). Figma may change them.

- **Writing to the canvas is in beta and free for now.** Figma says it will later be paid by use.
- **Read calls are limited on free seats.** On the Starter plan, or with a View or Collab seat, the
  tools that read from Figma are limited to 6 calls a month. Figma says tools that write are exempt
  from the rate limits. Checking a board by screenshot is a read, so a free seat may run out part
  way; if it does, look at the board yourself and tell Claude what to fix.
- **Diagrams:** flowcharts, sequence, state, entity and Gantt diagrams convert. Pie charts, mind
  maps, timelines and quadrant charts do not, and no emoji are allowed in diagram text.
- **Images** go in through the connector's upload tool. Whether an SVG lands as editable shapes or
  as a flat image on a FigJam board is one of the things not yet tested here.
- **New files land in Drafts.** Move a board into a team project before inviting editors.

## Keeping the prompts current

The prompts are written by [`make_prompts.py`](make_prompts.py), which reads the list of graphics and
counts the diagrams from the repo. After adding or removing files, run it again and update the table
above from [`prompts/INDEX.md`](prompts/INDEX.md):

```bash
python3 figma/make_prompts.py
```
