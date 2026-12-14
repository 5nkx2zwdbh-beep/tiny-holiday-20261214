#!/usr/bin/env python3
"""Name a tiny holiday for today, 140 characters in total.

A name plus a one-line way to celebrate it today. Standard
library only, deterministic, no network.
Revised after gate check: name plus ritual, 140 cap.
"""

import os
from pathlib import Path

LINE = (
    "National Warm Mug Day: hold your drink with both hands, "
    "look out a window, and do nothing for one full minute."
)
MAX_CHARS = 140
ANCHORS = ("warm mug day", "both hands", "one full minute")


def validate(line):
    """Gate: single trimmed line, 140 cap held, ritual doable."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "window" not in lowered:
        raise ValueError("the holiday lost its window")
    # A tiny holiday must be doable today with no props: a mug
    # you already own, a window, and one honest minute.
    assert "do nothing" in lowered, "the ritual is the pause"
    assert line.startswith("National"), "holidays get proclamations"
    assert len(line) <= 140, "the cap is the contest rule"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"holiday declared, {len(line)} chars, mug warm")


if __name__ == "__main__":
    main()
