#!/usr/bin/env python3
"""Write one loading screen tip for surviving everyday adult life.

The tip is a single sentence of at most 25 words, written deterministically
to $OUTPUT_DIR/entry.txt and printed to stdout. No input, no clock, no network.
"""

import os
import sys

TIP = "Tip: fold the laundry now, or tomorrow you will wear the same shirt twice and pretend it was a choice."


def main() -> int:
    words = TIP.split()
    assert 1 <= len(words) <= 25, "tip must be one sentence of at most 25 words"
    assert TIP.count(".") == 1 and TIP.endswith("."), "tip must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP + "\n")
    print(TIP)
    return 0


if __name__ == "__main__":
    sys.exit(main())
