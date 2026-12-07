#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — writes one original 4-line game pitch to /output/entry.txt."""
import os

PITCH = """The Last Receipt
Turning a shop's absurd receipts into evidence makes every checkout a mystery you can actually solve.
In the first 30 seconds, inspect three receipts, spot that one lists a melon bought before the shop opened, and pin it to a customer's timeline.
New customers, item lists, and misleading clues reshuffle each case, while nailing an optional deduction unlocks a harder case with a thinner paper trail."""

def main():
    lines = PITCH.split("\n")
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert len(PITCH) <= 800, f"pitch over 800 chars: {len(PITCH)}"
    assert len(PITCH.split()) <= 120, f"pitch over 120 words: {len(PITCH.split())}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")

if __name__ == "__main__":
    main()
