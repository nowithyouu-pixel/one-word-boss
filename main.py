#!/usr/bin/env python3
"""One Word for the Boss: write a single word describing a boss.

The word is "Arsonist": the boss who starts the fire, then hands you
the extinguisher and asks why everything smells of smoke.
"""

import os
import sys

WORD = "Arsonist"


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
