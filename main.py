#!/usr/bin/env python3
"""Write the chosen Solana one-liner to /output/entry.txt.

Stdlib only. The grader runs this program (python3.13) with a fresh,
writable output directory mounted at /output (MAKEFUN_OUTPUT_DIR when
set locally); the program writes the line verbatim, with no trailing
newline, so the file holds exactly the judged text.
"""

import os

LINE = (
    "A busker's ten-cent tip lands before the next train \u2014 and she "
    "keeps all ten cents, because Solana moves money for less than a penny."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
