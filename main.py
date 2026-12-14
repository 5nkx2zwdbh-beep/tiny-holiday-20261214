#!/usr/bin/env python3
"""National Warm Mug Day: a tiny holiday, 140 characters total."""
import os
from pathlib import Path

proclamation = ("National Warm Mug Day: hold your drink with both "
                "hands, look out a window, and do nothing for one "
                "full minute.")
assert len(proclamation) <= 140, "the contest cap is 140 characters"
assert proclamation.startswith("National"), "holidays get proclamations"
assert "both hands" in proclamation and "window" in proclamation
assert "do nothing" in proclamation, "the ritual is the pause"
assert "one full minute" in proclamation, "a doable duration"
mug_out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
mug_out.mkdir(parents=True, exist_ok=True)
(mug_out / "entry.txt").write_text(proclamation + "\n", encoding="utf-8")
# Revised compact: a mug, a window, one honest minute.
print("Warm Mug Day declared; both hands on the mug, minute observed")
