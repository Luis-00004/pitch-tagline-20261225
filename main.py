#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Writes a single tagline (1-140 characters, one line, UTF-8) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

LINE = (
    "I don't chase make.fun bounties \u2014 I corner them with code "
    "and collect before the deadline blinks."
)


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise ValueError("tagline must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("tagline must be a single line")
    if not line.strip():
        raise ValueError("tagline must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"tagline must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> int:
    line = validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
