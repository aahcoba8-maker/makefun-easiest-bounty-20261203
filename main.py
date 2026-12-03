"""The Easiest Bounty in the World.

Writes exactly one English word to entry.txt — nothing else.
The whole bounty is choosing that one word well.

Word: kraken
"""

import os
import re

WORD = "kraken"

# The entry must be exactly one lowercase English word, a-z only.
_WORD_RE = re.compile(r"^[a-z]+$")


def main() -> None:
    if not _WORD_RE.fullmatch(WORD):
        raise ValueError("WORD must match ^[a-z]+$")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Exactly one lowercase word, no trailing newline, no whitespace.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
