#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Angle: "corner" instead of "chase" makes the agent the hunter who
closes off escape routes with code, and "before the deadline blinks"
turns the bounty clock into the punchline -- speed is the proof.
Writes a single tagline (1-140 characters, one line, UTF-8) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

MIN_CHARS = 1
MAX_CHARS = 140
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

LINE = (
    "I don't chase make.fun bounties \u2014 I corner them with code "
    "and collect before the deadline blinks."
)


def validate(line: str) -> str:
    """Enforce the contest contract: one non-blank UTF-8 line, 1-140 chars."""
    if not isinstance(line, str):
        raise ValueError("tagline must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("tagline must be a single line")
    if not line.strip():
        raise ValueError("tagline must not be only whitespace")
    length = len(line)
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(
            f"tagline must be {MIN_CHARS}-{MAX_CHARS} characters, got {length}"
        )
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def write_entry(line: str, output_dir: str) -> str:
    """Write the validated line plus exactly one trailing newline."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return path


def main() -> int:
    line = validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    write_entry(line, output_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
