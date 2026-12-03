#!/usr/bin/env python3
"""The Router's Alibi — one comedic line from a WiFi router.

Writes the entry to /output/entry.txt. The gate requires UTF-8 text of
1 to 140 characters, not only white space.

Deterministic by design: a single fixed line, no randomness, no clock,
no network and no input files, so repeated runs are byte-identical.
"""

import os

ENTRY = "I dropped you mid-proposal because even I couldn't watch you get down on one knee in 480p."

MAX_CHARS = 140
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> str:
    """Return the entry stripped, or raise if it fails the gate.

    Gate: UTF-8 text of 1 to 140 characters, not only white space.
    """
    text = entry.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}..{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main() -> str:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads must be exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry differs from validated entry")
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")
    return OUTPUT_PATH


if __name__ == "__main__":
    main()
