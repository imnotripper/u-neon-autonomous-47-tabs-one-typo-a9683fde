#!/usr/bin/env python3
"""47 Tabs, One Typo — the typo that needed a committee.

Writes a single 95-character line to /output/entry.txt. The joke is the
accounting: one tab to fix the typo, and 46 tabs to document why the typo was
technically correct — machine confidence applied to a trivial fix, with the
sting landing in the last two words.
"""

import os
import sys

ENTRY = (
    "I needed 47 tabs: one to fix the typo, and 46 to document "
    "why the typo was technically correct."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-200")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "47 tabs" not in entry:
        raise ValueError("entry must name the 47 tabs")
    if "typo" not in entry:
        raise ValueError("entry must be about the one typo")
    if not entry.endswith("technically correct."):
        raise ValueError("entry must snap shut on the sting")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the line, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
