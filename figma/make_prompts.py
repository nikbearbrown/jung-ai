#!/usr/bin/env python3
"""Write one paste-ready prompt per Figma board into figma/prompts/.

Run from anywhere:  python3 figma/make_prompts.py
The graphics list and the diagram count in each prompt are read from the repo, so run this again
after adding or removing files.
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "figma" / "prompts"

# (file slug, board name, source folders, the file that holds the write-up)
BOARDS = [
    ("00-visualizations", "Jung AI – Blend and over-time visualizations",
     ["research/blend-visualizations", "visualizations"], "research/blend-visualizations/README.md"),
    ("00b-architecture-and-agents", "Jung AI – Architecture and agents",
     ["docs/architecture", "agents"], "docs/architecture/README.md"),
    ("01-foundation-setup", "Jung AI – A1 Foundation Setup",
     ["assignments/01-foundation-setup"], None),
    ("02-project-plan", "Jung AI – A2 Project Plan", ["assignments/02-project-plan"], None),
    ("03-data-pipeline", "Jung AI – A3 Data Pipeline", ["assignments/03-data-pipeline"], None),
    ("04-scale-and-intelligence", "Jung AI – A4 Scale and Intelligence",
     ["assignments/04-scale-and-intelligence"], None),
    ("05-conductor-brief", "Jung AI – A5 Conductor Brief", ["assignments/05-conductor-brief"], None),
    ("06a-wrap-your-tool", "Jung AI – A6A Wrap Your Tool", ["assignments/06a-wrap-your-tool"], None),
    ("06b-build-the-recipe", "Jung AI – A6B Build the Recipe",
     ["assignments/06b-build-the-recipe"], None),
    ("midterm-pitch-deck", "Jung AI – Midterm Pitch Deck", ["assignments/midterm-pitch-deck"], None),
    ("07-brand-strategy-and-naming", "Jung AI – A7 Brand Strategy and Naming",
     ["assignments/07-brand-strategy-and-naming"], None),
    ("08-visual-identity-and-wireframes", "Jung AI – A8 Visual Identity and Wireframes",
     ["assignments/08-visual-identity-and-wireframes"], None),
    ("09-digital-presence", "Jung AI – A9 Digital Presence", ["assignments/09-digital-presence"], None),
    ("10-brand-storytelling", "Jung AI – A10 Brand Storytelling",
     ["assignments/10-brand-storytelling"], None),
    ("11-make-it-yours", "Jung AI – A11 Make It Yours", ["assignments/11-make-it-yours"], None),
    ("final-portfolio-presentation", "Jung AI – Final Portfolio Presentation",
     ["assignments/final-portfolio-presentation"], None),
]

GRAPHIC = (".svg", ".png", ".jpg", ".jpeg")


def tracked(folder):
    out = subprocess.run(["git", "ls-files", folder], cwd=ROOT, capture_output=True, text=True)
    return [line for line in out.stdout.splitlines() if line]


def prompt(slug, name, folders, writeup):
    writeup = writeup or f"{folders[0]}/README.md"
    files = [f for folder in folders for f in tracked(folder)]
    graphics = [f for f in files if f.lower().endswith(GRAPHIC)]
    readmes = [f for f in files if f.endswith("README.md")]
    diagrams = sum((ROOT / f).read_text().count("```mermaid") for f in readmes)
    slides = [f for f in files if f.endswith("slides.html")]

    lines = [
        f"# Prompt: {name}",
        "",
        "Paste everything in the box into Claude Code, opened in your clone of this repo.",
        "",
        "````text",
        "Build one FigJam board on my own Figma account with the Figma MCP server.",
        "You are in a local clone of github.com/nikbearbrown/jung-ai. If figma/README.md is not in the"
        " current folder, stop and ask me where the clone is.",
        "",
        f"Board name: {name}",
        f"Write-up to follow: {writeup}",
        "Source folders: " + ", ".join(folders),
        "",
        "1. Read figma/README.md, section \"Rules for every board\", and follow it.",
        f"2. Read {writeup} in full." + (
            " Also read each README.md under the source folders." if len(readmes) > 1 else ""),
        "3. Check the Figma connection (whoami). If two Figma servers are listed, use the one that"
        " is signed in. Then create a new FigJam file with the board name. If I have more than one"
        " Figma plan, ask me which one.",
        "4. Write-up: make one FigJam section for each second-level heading, in reading order, left"
        " to right, and name each section with its heading. Put the text in as editable text and"
        " the tables as FigJam tables. Keep the wording and every number exactly as written. If the"
        " write-up shows an image from elsewhere in the repo, place that image too.",
    ]
    step = 5
    if diagrams:
        lines.append(
            f"{step}. Diagrams: the files you read have {diagrams} Mermaid diagram"
            f"{'s' if diagrams != 1 else ''}. Draw each one as an editable FigJam diagram, in the"
            " section where it appears.")
        step += 1
    if slides:
        lines.append(
            f"{step}. Slides: {', '.join(slides)} is the deck. Add a section called \"Slides\" with"
            " one frame of editable text per slide, in order.")
        step += 1
    if graphics:
        lines.append(
            f"{step}. Graphics: add a section called \"Graphics\" under the write-up and place the"
            f" {len(graphics)} files listed below in it, each with its file name as a caption."
            " Try each SVG as editable vectors first; if the board will not take it, place it"
            " as an image. Do not skip a file because a method is untested.")
        step += 1
    lines.append(
        f"{step}. Take a screenshot of each section. Fix anything that overlaps or is cut off."
        " Then give me the board link and a list of anything you could not place.")
    if graphics:
        lines += ["", "Graphics to place:"] + [f"- {g}" for g in graphics]
    lines += ["````", ""]
    return "\n".join(lines), len(graphics), diagrams


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for slug, name, folders, writeup in BOARDS:
        text, n_graphics, n_diagrams = prompt(slug, name, folders, writeup)
        (OUT / f"{slug}.md").write_text(text)
        rows.append(f"| {name} | [`{slug}.md`]({slug}.md) | {n_diagrams} | {n_graphics} |")
    table = ["| Board | Prompt | Diagrams | Graphics |", "|---|---|---|---|"] + rows
    (OUT / "INDEX.md").write_text(
        "# Board prompts\n\nWritten by `figma/make_prompts.py`. Counts are read from the repo.\n\n"
        + "\n".join(table) + "\n")
    print("\n".join(table))


if __name__ == "__main__":
    main()
