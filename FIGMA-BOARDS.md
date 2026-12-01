# Jung AI Figma boards

Fifteen FigJam boards on Nik Bear Brown's Figma account, built 30 November 2026. Each is set so
anyone with the link can view.

| Board | Link | Built from |
|---|---|---|
| Blend and over-time visualizations | https://www.figma.com/board/SWiHwDJk33dYQXFpMo9FMG/ | [`research/blend-visualizations/`](research/blend-visualizations/) |
| Assignment 1: Foundation Setup | https://www.figma.com/board/2YHV9BCGJWskoMxN4f7ToN/ | [`assignments/01-foundation-setup/`](assignments/01-foundation-setup/) |
| Assignment 2: Project Plan | https://www.figma.com/board/8iRiWPjCNMOrt86AYDXNj9/ | [`assignments/02-project-plan/`](assignments/02-project-plan/) |
| Assignment 3: Data Pipeline | https://www.figma.com/board/4gavRqIUG2zrcYnRPNj9wT/ | [`assignments/03-data-pipeline/`](assignments/03-data-pipeline/) |
| Assignment 4: Scale and Intelligence | https://www.figma.com/board/vKT9vf1vgr61nEGnjmhvD5/ | [`assignments/04-scale-and-intelligence/`](assignments/04-scale-and-intelligence/) |
| Assignment 5: Conductor Brief | https://www.figma.com/board/56rVh5YzAROzhpvO1RpBXS/ | [`assignments/05-conductor-brief/`](assignments/05-conductor-brief/) |
| Assignment 6A: Wrap Your Tool | https://www.figma.com/board/9GPmdJmzVgTBhEN35zRpVF/ | [`assignments/06a-wrap-your-tool/`](assignments/06a-wrap-your-tool/) |
| Assignment 6B: Build the Recipe | https://www.figma.com/board/0np8oCMUUobAMONuaDD7fj/ | [`assignments/06b-build-the-recipe/`](assignments/06b-build-the-recipe/) |
| Midterm: Pitch Deck | https://www.figma.com/board/BRs7fNanOUjnvsrf14nwwb/ | [`assignments/midterm-pitch-deck/`](assignments/midterm-pitch-deck/) |
| Assignment 7: Brand Strategy and Naming | https://www.figma.com/board/QLT5duOhHVicsEZ7Wn5tDk/ | [`assignments/07-brand-strategy-and-naming/`](assignments/07-brand-strategy-and-naming/) |
| Assignment 8: Visual Identity and Wireframes | https://www.figma.com/board/lPVWH7VHOwlcC9eZ2gsutv/ | [`assignments/08-visual-identity-and-wireframes/`](assignments/08-visual-identity-and-wireframes/) |
| Assignment 9: Digital Presence | https://www.figma.com/board/AlUYCX8AZNANy7c77cgisE/ | [`assignments/09-digital-presence/`](assignments/09-digital-presence/) |
| Assignment 10: Brand Storytelling | https://www.figma.com/board/jioBCYTyXuiAxaZZeKYDhY/ | [`assignments/10-brand-storytelling/`](assignments/10-brand-storytelling/) |
| Assignment 11: Make It Yours | https://www.figma.com/board/xwdYP4SVHd3cNOwVIVIPXo/ | [`assignments/11-make-it-yours/`](assignments/11-make-it-yours/) |
| Final: Portfolio Presentation | https://www.figma.com/board/fJZqpqWnnNuGr0zQMhsTI2/ | [`assignments/final-portfolio-presentation/`](assignments/final-portfolio-presentation/) |

## What is on them

- **The visualization board** holds the 25 charts as vector graphics, so shapes and text can be
  edited in Figma.
- **Each assignment board** holds the write-up as page images, in reading order, seven to a row,
  with that assignment's graphics and screenshots underneath. The pages are pictures of the
  README, so their text cannot be edited in Figma; edit the README and rebuild.
- The boards are in Drafts. Figma only allows inviting editors after a draft is moved into a team
  folder.

## How they were made

The Figma connector was not signed in, so the boards were built in the browser: page images are
rendered from each `README.md` (pandoc, then Chrome print, then PNG), pushed to the
`figma-board-assets` branch, and dropped onto new boards by script. The board layouts are in
`boards2.json` on that branch. Two boards (the visualization board and Assignment 2) were made
first with a looser layout, so their items sit further apart.

## Build your own copies

To make these boards on your own Figma account with the Figma connector, with editable text in
place of page images, follow [`figma/README.md`](figma/README.md).
