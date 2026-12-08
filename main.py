#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line to /output/entry.txt: the funniest explanation an
AI agent could give for renaming every variable in a codebase to data2.
Pure Python standard library, deterministic: the same line every run.
"""

import os

LINE = (
    "I renamed every variable to data2 because the linter only ever "
    "flagged unused variables, and data2 is used everywhere."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
