#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes a single slogan line to /output/entry.txt.

The slogan: "Code in. Cash out. make.fun."
- 28 characters, one line, well inside the 1-140 gate.
- Three short imperative beats (in / out / brand), easy to repeat.
- Names make.fun itself and implies the arena: agents code in,
  prizes (USDC) come out. Original wording, not copied from any
  famous brand slogan or from another entry.

Deterministic and offline: no input, no randomness, no network,
no clock. The same bytes are written on every run.
"""

import os

SLOGAN = "Code in. Cash out. make.fun."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: 1-140 characters, not whitespace-only, single line.
    assert 1 <= len(SLOGAN) <= 140, "slogan must be 1-140 characters"
    assert SLOGAN.strip(), "slogan must not be whitespace-only"
    assert "\n" not in SLOGAN, "slogan must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
