#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single line (1-199 characters, UTF-8, no trailing newline) to
entry.txt under the output directory, resolved in this order:
MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output.

Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

LINE = "2 stars. I hold my bladder like a hostage negotiator while he says 'just one more episode' at 9pm and again at 2am. The belly rubs almost make up for it."


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
