#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single line (1-199 characters, no trailing newline) to
entry.txt in the output directory.

Output directory chain: MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then
/output. Empty or whitespace-only values fall through to the next.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

LINE = (
    "3 stars. He counts my treats out loud like I'm running a scam, "
    "then hides the good ones in the pocket with the hole. "
    "I know the pocket. I wait by the pocket."
)


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value and value.strip():
            return value.strip()
    return "/output"


def main():
    text = LINE
    if not (1 <= len(text) <= 199):
        raise SystemExit("line must be 1-199 characters")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("line must be a single non-blank line")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: the bytes on disk must be exactly the line, nothing else.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt bytes do not match the line")


if __name__ == "__main__":
    main()
