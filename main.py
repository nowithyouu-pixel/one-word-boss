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
    expected = WORD.encode("utf-8")
    if not (1 <= len(expected) <= 30) or expected != expected.strip():
        raise ValueError("entry word fails the gate: must be 1-30 non-blank bytes")
    with open(out, "wb") as f:
        f.write(expected)
    # Self-check: read the file back and refuse to exit cleanly unless the
    # bytes on disk are exactly the word, no trailing newline, no extra data.
    with open(out, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError(
            f"self-check failed: wrote {actual!r}, expected {expected!r}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
