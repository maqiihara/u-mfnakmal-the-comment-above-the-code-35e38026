#!/usr/bin/env python3
"""The Comment Above the Code — make.fun entry.

Writes one line, at most 200 characters, as if it were the comment a
developer left above fragile production code: funny because it is true.
"""

import os

ENTRY = (
    "# Yes, the sleep(3) is load-bearing. No, I don't know why either. "
    "Remove it and the payments service falls over. I checked. Twice."
)


def validate(text):
    """Check the entry against the gate: UTF-8, 1-200 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if not 1 <= len(text) <= 200:
        return False
    text.encode("utf-8")
    # A comment line must carry real words, not just punctuation or a bare marker.
    if not any(ch.isalnum() for ch in text):
        return False
    return True


def main():
    if not validate(ENTRY):
        raise SystemExit("entry failed validation")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
