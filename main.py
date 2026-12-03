#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes the chosen one-star review of Earth, filed by a disappointed alien
tourist, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Gate (from the competition kit): entry.txt must be UTF-8 text of 1 to 250
characters, not only whitespace, at most two sentences, one line.
Python 3 stdlib only.
"""

import os

ENTRY = (
    "I booked a beach holiday and spent three days in a metal tube breathing "
    "recycled air beside a man eating a boiled egg, then paid extra for the "
    "privilege. One star; the planet is beautiful from orbit, which is the "
    "only sensible place to view it from."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
