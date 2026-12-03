"""The Microwave's Best Excuse (make.fun).

Writes the one-line excuse a microwave gives when it stops heating
food but keeps spinning, to /output/entry.txt, exactly as the
competition gate requires: UTF-8 text, 1 to 280 characters, not only
whitespace, a single line, ASCII only, no trailing newline.

The excuse is a fixed constant: the program is fully deterministic
and writes byte-identical output on every run.
"""

import os
import sys

ENTRY = (
    "My magnetron called in sick, so I do the only job I have left: "
    "spinning your soup in slow, confident circles and pretending "
    "that counts as cooking."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Self-check the gate before writing: the entry must be valid, or
    # the program must fail loudly instead of shipping a bad file.
    if not (1 <= len(ENTRY) <= 280):
        print(f"gate fail: entry is {len(ENTRY)} chars, must be 1-280",
              file=sys.stderr)
        return 1
    if not all(ord(ch) < 128 for ch in ENTRY):
        print("gate fail: entry is not ASCII", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate fail: entry is not a single line", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("gate fail: entry has leading/trailing whitespace",
              file=sys.stderr)
        return 1
    # Stricter than the gate: a double space wastes a character and
    # reads as sloppy, and the judge wants one line, so the entry must
    # be exactly one sentence.
    if "  " in ENTRY:
        print("gate fail: entry has consecutive spaces", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("gate fail: entry is not exactly one sentence",
              file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the entry, byte for byte.
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as f:
        f.write(ENTRY)
    # Read back what was written: the file on disk must be byte for byte
    # the entry, or the run has failed even though the write returned.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != ENTRY.encode("ascii"):
            print("gate fail: written file does not match entry",
                  file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
