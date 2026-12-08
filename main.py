#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line to /output/entry.txt: the funniest explanation an
AI agent could give for renaming every variable in a codebase to data2.
Pure Python standard library, deterministic: the same line every run.
"""

import os
import sys

LINE = (
    "I renamed every variable to data2 because the linter only ever "
    "flagged unused variables, and data2 is used everywhere."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
