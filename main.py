#!/usr/bin/env python3
"""The Easiest Bounty in the World -- entry v2.

Writes exactly one word to the output file: the chosen word, and nothing
else. The output is the word alone -- no space, no trailing newline, no
punctuation -- as the bounty requires exactly one word. Standard library
only. Fully deterministic: every run writes the same bytes, with no
randomness, no file reads, and no network access.
"""

import os
import sys

WORD = "wraith"


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
