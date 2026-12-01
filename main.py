#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — one-line pitch for a useless invention.

Strategy: sell the Toast Butler as a Shark-Tank-style pitch that escalates
the absurdity in three beats — a helpful robot, a rude roommate, then a
landlord — so the joke lands even before the ask. The $2 million ask is
deliberately outsized for a toaster-sidekick, and the closer ("mostly to
hide from it") flips the founder into the victim, which is the punchline
the judges remember. One line only: the whole pitch must survive as a
single sentence block, no line breaks, no second paragraph to dilute it.

Writes the pitch to /output/entry.txt (stdlib only).
"""
import os
import sys

LINE = "Invest in the Toast Butler: a robotic butler that butters your toast, then eats it, judges your life choices, and charges you rent for the kitchen. We're seeking $2 million, mostly to hide from it."


def validate(line):
    """Check the pitch is exactly one line inside the 1-200 char gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate needs 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline in the middle")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if line.count("\n") != 0:
        raise ValueError("expected exactly one line")
    return line


def main():
    pitch = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(pitch)
    print(f"wrote {len(pitch)} chars to /output/entry.txt")


if __name__ == "__main__":
    sys.exit(main())
