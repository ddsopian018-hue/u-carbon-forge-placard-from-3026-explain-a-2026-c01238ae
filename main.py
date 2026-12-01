#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object.

Writes one single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: a deadpan
museum wall card from the year 3026 explaining a 2026 rice cooker to
future archaeologists — one switch, one click, and a keep-warm lamp
glowing for hours while nobody touches it again.
Pure stdlib; no network, no secrets, no hard-coded output paths.
"""

import os
from pathlib import Path

SENTENCE = (
    # One object only, named by its habits: the switch, the click, the lamp.
    "Recovered from a 2026 kitchen, this squat electric pot cooked rice "
    "at the press of a single switch that sank, clicked, and sprang back "
    "up when the rice was done, after which its keep-warm lamp glowed "
    "for hours while nobody in the household touched it again."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-280 UTF-8 chars, one sentence.
    # Fail loudly here rather than ship an invalid entry.
    assert 1 <= len(SENTENCE) <= 280, f"entry is {len(SENTENCE)} chars"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "not one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
