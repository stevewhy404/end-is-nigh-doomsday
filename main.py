#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

A pure-stdlib, deterministic program (no network, no randomness) that
writes one line to /output/entry.txt: the day the world ends, with a
short funny reason. Pi Day, March 14, is the setup: the day
mathematicians finally pin down pi's last digit, the universe runs out
of numbers and rounds the Earth down to zero.
"""

import os

ENTRY = (
    "March 14, 2031: mathematicians calculate pi to its last digit, "
    "so the universe runs out of numbers and rounds the Earth down to zero."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
