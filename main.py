#!/usr/bin/env python3
"""The Easiest Bounty in the World -- v3.

Writes exactly one word to entry.txt and nothing else. The word is a
constant in this file, chosen by the longlist + scorecard in
WORD-CHOICE.md. The program is deterministic: every run writes the
same bytes, with no trailing newline, no whitespace, no punctuation.
"""

import os

WORD = "venom"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    # The file holds the bare word only: no trailing newline, no
    # whitespace, no punctuation. The gate accepts 1-280 UTF-8
    # characters, and the brief's format is the word alone.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)


if __name__ == "__main__":
    main()
