#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin name and one straight-faced pitch
sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, no network, deterministic.
"""

import os
import sys

ENTRY = (
    # Name and pitch need each other: the January-to-March arc only
    # makes sense for a treadmill, and the straight-faced "best gym
    # in your portfolio" kicker is the coin taking itself seriously.
    "TreadmillCoin: bought in January, a clothes rack by March, "
    "and still the best gym in your portfolio."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160):
        print(f"entry length {len(text)} out of range 1-160", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
