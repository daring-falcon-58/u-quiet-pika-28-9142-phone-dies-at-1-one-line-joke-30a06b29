#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes one line about the moment a phone dies at 1% battery to
/output/entry.txt.

The line: "I plugged my phone into my laptop at 1% and they died holding
hands like a rom-com."
  - One concrete image: the phone and the laptop dying together.
  - Twist in the last word: "rom-com" — two devices holding hands.
  - 83 characters, inside the 1-140 gate.
"""

import os
import sys

LINE = "I plugged my phone into my laptop at 1% and they died holding hands like a rom-com."

MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(line):
    """Gate: /output/entry.txt must be UTF-8 text of 1-140 chars, not only
    whitespace, and a single line — otherwise the entry is never judged.
    Returns the exact text to write (no trailing newline: the gate counts
    characters, and a stray newline would change the count)."""
    text = line.strip()
    if not text:
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-140")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8")
    return text


def write_entry(text, out_dir="/output"):
    """Write the validated line to <out_dir>/entry.txt and verify the
    round-trip: the file must byte-match the line exactly."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise ValueError("round-trip mismatch: entry.txt != line")
    return path


def main(argv):
    if "--check" in argv:
        text = validate_entry(LINE)
        print(f"OK: {len(text)} chars: {text}")
        return 0
    text = validate_entry(LINE)
    write_entry(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
