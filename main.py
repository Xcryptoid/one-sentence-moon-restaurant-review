#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only: the grader runs `python3 -P -s main.py` with no network.
"""

import os
import sys

ENTRY = "There is no atmosphere \u2014 literally, none \u2014 the dust arrives cold after a three-day wait, the bill is mostly the rocket that brought you here, but the window seat looks out on the whole of Earth, so I would book it again."


def main() -> int:
    # Gate: the entry must be one sentence of 1-240 characters.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        print(f"entry is {len(text)} chars, must be 1-240", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and confirm the file holds exactly the entry we gated.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch: entry.txt does not match the entry", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
