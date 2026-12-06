#!/usr/bin/env python3
"""Vibe Check entry: a program whose whole job is to describe its own vibe."""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The one line this codebase emits: it describes itself, then double-checks.
LINE = (
    "main.py is the whole codebase, one file whose only job is to describe "
    "its own vibe, and it still runs a length check before it believes a "
    "word of it."
)


def validate(line):
    """Gate check: one non-blank line, 1-199 characters."""
    if not line or line != line.strip():
        raise ValueError("line must be non-blank with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(line)}")


def main():
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
