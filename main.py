#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — Make.fun entry.

Writes one line to /output/entry.txt.
Gate: 1-200 UTF-8 characters, no trailing newline.
"""

import os

LINE = "Our team's 'quick sync' has a calendar invite, an agenda doc, and a follow-up meeting to discuss the meeting — the only thing it never produces is a decision."

# Competition gate: the entry text must be 1-200 UTF-8 characters.
MAX_CHARS = 200


def validate(text):
    """Check the entry against the competition gate."""
    size = len(text.encode("utf-8"))
    if not 1 <= size <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} UTF-8 chars, got {size}"
        )


def main():
    text = LINE
    validate(text)
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file must hold exactly the line, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


# Entry for the make.fun bounty — one line, 200 chars max.
if __name__ == "__main__":
    main()
