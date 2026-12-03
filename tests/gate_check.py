"""Local gate check for the alarm clock excuse entry.

Mirrors the sealed scorer's gate: /output/entry.txt must be UTF-8
text of 1 to 100 characters, not only whitespace, plus the stricter
house rules this entry holds itself to: pure ASCII, a single line,
exactly one sentence, no trailing newline.
"""

import sys

ENTRY_PATH = "/output/entry.txt"


def main() -> int:
    with open(ENTRY_PATH, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises on non-UTF-8
    ok = True

    def check(name, passed, detail=""):
        nonlocal ok
        print(f"{'PASS' if passed else 'FAIL'} {name} {detail}")
        ok = ok and passed

    check("utf-8", True)
    check("length 1-100", 1 <= len(text) <= 100, f"({len(text)} chars)")
    check("not only whitespace", text.strip() != "")
    check("ascii only", all(ord(c) < 128 for c in text))
    check("single line", "\n" not in text and "\r" not in text)
    check("no trailing newline", not text.endswith("\n"))
    check("exactly one sentence",
          text.count(".") == 1 and text.endswith("."))
    check("no double space", "  " not in text)
    print(f"entry: {text}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
