"""One headless Claude Code call (no API key). Saves the model's first answer, unedited, as the baseline.

On 30 November 2026 this was first run as a one-line shell script with the same command. It is kept
as Python so the folder holds only Markdown, Python and SVG. Running it again overwrites the saved
answer with a new one, so the answer in this folder is the first and only run.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
prompt = open(os.path.join(HERE, "prompt.md")).read()
out = subprocess.run(["claude", "-p", prompt], stdin=subprocess.DEVNULL, capture_output=True, text=True, cwd=HERE)
with open(os.path.join(HERE, "ai-first-answer.md"), "w") as f:
    f.write(out.stdout)
