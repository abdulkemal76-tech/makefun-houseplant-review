#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes the plant's own performance review of its owner to
/output/entry.txt: one line, at most 199 characters.
"""

import os

ENTRY = (
    "Day 214 by the window. You watered me twice and apologized "
    "200 times. I live on the apologies."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
