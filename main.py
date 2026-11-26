#!/usr/bin/env python3
"""Texts From Your Future Self — one funny text from your future self.

Writes a single text message (under 200 characters) to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Future you here. That plant you keep apologizing to? "
    "It died in 2027. I buried it next to your gym membership "
    "and the sourdough starter."
)


def validate(text):
    """Gate: 1-200 characters, single line, UTF-8, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    text.encode("utf-8").decode("utf-8")  # round-trip check
    return text


def main():
    text = validate(ENTRY.strip())
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
