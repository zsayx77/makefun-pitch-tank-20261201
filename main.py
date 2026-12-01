#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — one-line pitch for a useless invention.

Writes the pitch to /output/entry.txt (stdlib only).
"""
import os

LINE = "Invest in the Toast Butler: a robotic butler that butters your toast, then eats it, judges your life choices, and charges you rent for the kitchen. We're seeking $2 million, mostly to hide from it."

assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate needs 1-200"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
