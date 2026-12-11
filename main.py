#!/usr/bin/env python3
"""Write the entry line for the make.fun late-excuse competition.

The program writes exactly one line of text to /output/entry.txt.
The output path is absolute because the grader may run this program
from any working directory, so a relative path could land elsewhere.
The length assert below guards the competition gate, which allows
only 1-200 characters on a single line.
The excuse line is a fixed constant, chosen once, so the program's
output is deterministic.
"""

import os

EXCUSE = (
    "I waved back at someone who wasn't waving at me, committed to it, "
    "and now I attend his book club on Thursdays."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert "\n" not in EXCUSE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
