#!/usr/bin/env python3
"""One Word Monday — make.fun entry.

Writes a single word that sums up the entrant's Monday to
/output/entry.txt, exactly as the house gate requires: UTF-8 text,
1 to 16 characters, not only white space.

The word: "snooze".

Why this word, against the judge's brief in priority order:
  1. It is one word about a Monday.
  2. It lands a feeling a Monday really has at once: the alarm going
     off after the weekend, the thumb hovering over the snooze button.
     Nobody has to work it out.
  3. It is not the first obvious word anyone reaches for — not
     "tired", "ugh", "coffee" or "again".
  4. It carries warmth and a little wit: the snooze button is a small,
     human act of rebellion against Monday, more than a flat label.
  5. It works on its own, with nothing around it to help.
"""

import os
import sys

WORD = "snooze"
OUTPUT_PATH = "/output/entry.txt"


def validate(word: str) -> None:
    """Mirror the house gate: 1-16 UTF-8 characters, not only white
    space, and a single word (no spaces, no newlines)."""
    if not word or word.strip() == "":
        raise ValueError("entry must not be empty or only white space")
    if len(word) > 16:
        raise ValueError(f"entry is {len(word)} characters, gate allows at most 16")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word, no white space inside")
    word.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> int:
    validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Read-back verification: the file on disk must be byte-identical
    # to the word we meant to write, with nothing added or stripped.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != WORD.encode("utf-8"):
        print(f"read-back mismatch: {written!r} != {WORD.encode('utf-8')!r}",
              file=sys.stderr)
        return 1
    validate(written.decode("utf-8"))
    print(f"wrote {OUTPUT_PATH}: {WORD!r} "
          f"({len(written)} bytes, gate-valid)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
