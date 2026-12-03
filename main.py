"""The Alarm Clock's Funniest Excuse (make.fun).

Writes the one-line excuse an alarm clock gives for failing to wake
its owner, to /output/entry.txt, exactly as the competition gate
requires: UTF-8 text, 1 to 100 characters, not only whitespace, a
single line, ASCII only, no trailing newline.

The excuse is a fixed constant: the program is fully deterministic
and writes byte-identical output on every run.
"""

import os
import sys

ENTRY = (
    "I set the alarm for 7, but my hands slipped and landed "
    "on 'someday' instead."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> str | None:
    """Return an error message if the entry fails the gate, else None."""
    if not (1 <= len(entry) <= 100):
        return f"gate fail: entry is {len(entry)} chars, must be 1-100"
    if not all(ord(ch) < 128 for ch in entry):
        return "gate fail: entry is not ASCII"
    if "\n" in entry or "\r" in entry:
        return "gate fail: entry is not a single line"
    if entry != entry.strip():
        return "gate fail: entry has leading/trailing whitespace"
    if "  " in entry:
        return "gate fail: entry has consecutive spaces"
    if entry.count(".") != 1 or not entry.endswith("."):
        return "gate fail: entry is not exactly one sentence"
    return None


def main() -> int:
    # Self-check the gate before writing: the entry must be valid, or
    # the program must fail loudly instead of shipping a bad file.
    err = validate(ENTRY)
    if err is not None:
        print(err, file=sys.stderr)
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
