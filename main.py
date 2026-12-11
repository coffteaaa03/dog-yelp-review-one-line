#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You (make.fun entry).

Writes one Yelp-style review from the dog's point of view
to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = "3 stars: Dan hides my pill in cheese at 8 a.m., whispers 'fooled him' to the fridge; I stash the pills under the rug—14 so far. Terrible pharmacy, excellent cheese service."


def main() -> None:
    # Fail fast if the entry ever breaks the gate (1 line, 1-199 chars):
    # a silent invalid write would fail grading with no clue why.
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be one line of 1-199 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
