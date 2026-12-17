#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes /output/entry.txt: one sentence of at most 25 words explaining a
modern job so a grandmother both understands it and laughs.
The gate is UTF-8 text of 1 to 200 characters.
"""

import os

ENTRY = (
    "Grandma, I train AI chatbots: I teach a very confident robot to say "
    "'I don't know' before it invents your soup recipe."
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")
    return text


def main():
    validate(ENTRY)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    with open(target, encoding="utf-8") as fh:
        validate(fh.read())
    print(f"wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {target}")


if __name__ == "__main__":
    main()
