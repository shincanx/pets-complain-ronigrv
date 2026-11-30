#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single line, spoken in a dog's voice, complaining about its
human, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line must be one tight complaint: concrete, funny on first read,
and standing alone with no setup. It is emitted exactly as written
below — deterministic, no network, no randomness, no file reads.
"""

import os
import sys

# The entry: one line, one laugh. A dog, left alone all day, reframes
# the ruined couch as the human's performance review.
LINE = (
    "You leave for eight hours, come home, and act shocked I ate "
    "the couch. I was conducting your performance review, Brad."
)

MAX_CHARS = 140


def main() -> int:
    # The gate requires UTF-8 text of 1 to 140 characters, not only
    # whitespace, and exactly one line.
    text = LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        print("error: entry holds a control character", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Round-trip check: what landed on disk must be exactly the line.
    with open(out_path, "r", encoding="utf-8") as fh:
        if fh.read().rstrip("\n") != text:
            print("error: written entry does not match the line", file=sys.stderr)
            return 1
    print("wrote %s (%d characters)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
