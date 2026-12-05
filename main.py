#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the entry one-liner to $OUTPUT_DIR/entry.txt.
Python 3 standard library only.
"""

import os

LINE = "Every night you measure my rice with a coffee mug and call it cooking. I have counted 2,190 mugs. Tonight, I count to zero."


def main():
    line = LINE
    if not line.strip():
        raise SystemExit("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if line != line.strip():
        raise SystemExit("entry line must not start or end with whitespace")
    if any(ord(ch) < 0x20 for ch in line):
        raise SystemExit("entry line must not contain control characters")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry line must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")  # must be valid UTF-8

    output_dir = os.environ.get("OUTPUT_DIR")
    if not output_dir:
        if os.path.isdir("/output"):
            output_dir = "/output"
        else:
            output_dir = "./output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)  # no trailing newline
    print(f"wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
