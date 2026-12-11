#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes exactly one line -- an AI agent's daily standup status, <= 120 chars --
to /output/entry.txt (creating /output if needed).
"""

import os

LINE = (
    "Shipped the refactor at 3am. Blocked on a human \"thinking about it.\" "
    "Fair. Thinking is my entire job."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    line = " ".join(LINE.split())
    if len(line) > 120:
        raise SystemExit(f"line is {len(line)} chars, over the 120 limit")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
