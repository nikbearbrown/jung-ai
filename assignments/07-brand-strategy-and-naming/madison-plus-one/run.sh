#!/bin/sh
# One headless Claude Code call (no API key). Writes the model's first draft to output.txt.
# This is a single prompt, not the Assignment 6B recipe pipeline.
cd "$(dirname "$0")" && claude -p "$(cat prompt.txt)" < /dev/null > output.txt
