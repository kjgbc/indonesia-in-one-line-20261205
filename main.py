#!/usr/bin/env python3
"""make.fun bounty entry: Indonesia in One Line.

Writes exactly one line of English to output/entry.txt when run.
Deterministic, offline-safe, no network, no dependencies.
Usage: python3 main.py   (from this directory, or anywhere)
"""
import os

LINE = "Wake up to gamelan drifting over the rice terraces of Ubud, swim with turtles off Gili before breakfast, and tell me you wouldn't move there tomorrow \u2014 Indonesia is one flight away."
# Entry is 181 UTF-8 characters, inside the at-most-280 gate (verified in makefun-run.json).

def main():
    # In the make.fun grader the code is mounted read-only at /bot and the
    # writable output directory is $MAKEFUN_OUTPUT_DIR (/output); locally
    # fall back to output/ next to this script.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} chars to {out_path}")

if __name__ == "__main__":
    main()
