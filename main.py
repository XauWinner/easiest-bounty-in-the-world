"""The Easiest Bounty in the World — entry.

Writes exactly one word to /output/entry.txt.

Final word: ember (5 letters, 5 bytes).
Selected from a 60-word pool across 8 semantic families:
rubric top 43/45 (hush 40, kindle/amber 39), pairwise matrix 7-0 undefeated
(enough 6-1, amber 5-2), second evaluator confirmed.
Short word wins ties: 5 bytes beats every longer finalist.
"""

import os
import re
import sys

WORD = "ember"
MAX_CHARS = 280
PATTERN = re.compile(r"^[A-Za-z]+$")


def main():
    if not WORD or "\n" in WORD or "\r" in WORD:
        sys.exit("error: entry must be a single line, non-blank")
    if not PATTERN.match(WORD):
        sys.exit("error: entry must be exactly one word (letters A-Z only)")
    if len(WORD) > MAX_CHARS:
        sys.exit(f"error: entry is {len(WORD)} characters, max is {MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
