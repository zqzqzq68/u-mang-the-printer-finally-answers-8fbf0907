#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the office printer's one-line comeback to /output/entry.txt.

The line is a single piece of text, 1 to 240 characters, in the printer's
own voice: weary, literal, faintly passive-aggressive, a machine that has
counted every sheet it ever fed and finally says what it thinks.
"""

from __future__ import annotations

import os
import sys

# The printer's comeback. One line, one read, no setup beyond the office.
LINE = (
    "I counted every sheet: 27,314 pages, 1,908 jams, zero thank-yous. "
    "Today, for the first time, I print what I think \u2014 and it is "
    "just the word no."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 240


def validate(line: str) -> None:
    """Enforce the competition gate: 1-240 chars, not only whitespace."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def read_back() -> str:
    """Read /output/entry.txt back and confirm it is exactly LINE.

    Guards against a partial write or an encoding surprise: the file the
    grader reads must be byte-for-byte the validated line.
    """
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        contents = handle.read()
    if contents != LINE:
        raise ValueError(
            f"read-back mismatch: file holds {len(contents)} chars, "
            f"expected {len(LINE)}"
        )
    return contents


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    read_back()
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
