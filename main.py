#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

A fair review: full marks for food, walks and ball-throwing,
one star docked for the daily abandonment and the vacuum
situation, and a firm would-live-here-again. Writes the line
to /output/entry.txt and reads it back to verify.
"""

from pathlib import Path

ENTRY = (
    "Four stars: great human, feeds me, walks me, throws the ball. "
    "Docked one star for leaving every day and calling the vacuum "
    "cleaning. Would live here again."
)

TARGET = Path("/output") / "entry.txt"


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY + "\n", encoding="utf-8")
    written = TARGET.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
