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


def validate_entry(path: str) -> str:
    """Round-trip validation: re-read the written file and enforce the gate.

    Returns the entry text. Raises ValueError if any gate limit fails.
    """
    with open(path, "r", encoding="utf-8", newline="") as fh:
        text = fh.read()
    if not 1 <= len(text) <= 250:
        raise ValueError(f"entry length {len(text)} outside 1-250 characters")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    sentences = [s for s in text.split(". ") if s.strip()]
    if len(sentences) > 2:
        raise ValueError(f"entry has more than two sentences: {len(sentences)}")
    if text != ENTRY:
        raise ValueError("round-trip mismatch: file differs from ENTRY")
    return text


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    validate_entry(path)


if __name__ == "__main__":
    main()
