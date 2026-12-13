#!/usr/bin/env python3
"""Entry for the make.fun bathroom-mirror note bounty.

Writes one short sticky-note line to /output/entry.txt: the note a person
would leave on the bathroom mirror for someone they live with to find in
the morning. Pure Python stdlib, no network, deterministic output.
"""

import os

# The note itself. Warm first, then the small domestic confession that
# makes it sound like a real person wrote it before leaving the house:
# a compliment, two pieces of bad news, an apology, and the sign-off
# that says none of it matters much.
NOTE = (
    "Trust the mirror, you look great. Also we're out of toothpaste, "
    "and I ate the last croissant. Sorry. Love you."
)

# The gate accepts 1 to 140 characters of UTF-8 text.
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(NOTE) <= MAX_CHARS:
        raise ValueError(f"note is {len(NOTE)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in NOTE:
        raise ValueError("a mirror note is one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)
    # Read the file back and confirm it is byte-for-byte the note, so a
    # truncated or re-encoded write fails loudly instead of being judged.
    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    if written != NOTE.encode("utf-8"):
        raise ValueError("entry.txt does not match the note after writing")


if __name__ == "__main__":
    main()
