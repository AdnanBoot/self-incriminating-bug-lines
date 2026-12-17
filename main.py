#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny one-line self-incriminating bug-report subject line
to /output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = "My Wi-Fi stopped working right after I unplugged the router to let it rest"


def validate(line: str) -> str:
    """Enforce the competition gate: one line, 1-200 chars, not blank."""
    text = line.strip()
    if not text:
        raise ValueError("bug line must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("bug line must be a single line")
    if len(text) > 200:
        raise ValueError("bug line must be at most 200 characters")
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
