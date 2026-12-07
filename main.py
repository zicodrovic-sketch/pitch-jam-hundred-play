#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — writes one original 4-line game pitch to /output/entry.txt."""
import os

PITCH = """Borrowed Echo
You solve a room by recording sounds and making them happen again in the wrong places.
In 30 seconds, record a kettle's whistle, play it near a sleeping guard, and slip through the opened door.
Room layouts, sound-reactive objects, and recording limits recombine; players return to find a clean escape using fewer echoes."""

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
