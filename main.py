#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile: print one line (<=200 chars).

Chosen from 7 scored candidates (see NOTES.md): the fridge speaks in
first person, lists its specific contents as evidence, and closes on
the Tupperware its owner has avoided longer than his ex.
"""
import os

# Tightened after scoring: "he's avoided" over "he's been avoiding" so
# the punchline reaches "his ex" one beat sooner (rubric criteria 2, 5).
LINE = (
    "Ready to settle down, allegedly: I hold three mustards, one heroic "
    "egg, and a Tupperware he's avoided longer than his ex."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    print(LINE)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
