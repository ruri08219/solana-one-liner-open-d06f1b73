#!/usr/bin/env python3
"""Solana One-Liner Open: emit the entry line.

The entry is one line of copy pitching Solana to someone who has
never used the network. This program writes that line verbatim to
the grader's output file using only the Python standard library:
    /output/entry.txt             (grader)
    $MAKEFUN_OUTPUT_DIR/entry.txt (local runs)
No trailing newline is added, so the file holds exactly the text
the judge reads.
"""

import os
import sys

ENTRY = "A busker's ten-cent tip lands before the next train — and she keeps all ten cents, because Solana moves money for less than a penny."
MAX_CHARS = 200


def out_path() -> str:
    """Resolve the output file path for this run."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def write_entry() -> str:
    """Write the entry line and return the path written."""
    path = out_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


def verify_written(path: str) -> None:
    """Read the file back; fail loudly if it is not exactly ENTRY."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise SystemExit("written entry does not match the entry line")


def main() -> int:
    """Write the entry line; fail loudly if it breaks the gate."""
    if len(ENTRY) > MAX_CHARS or not ENTRY:
        raise SystemExit("entry line breaks the 1-200 character gate")
    verify_written(write_entry())
    return 0


if __name__ == "__main__":
    sys.exit(main())
