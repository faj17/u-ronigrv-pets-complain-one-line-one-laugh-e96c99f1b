"""Pets Complain: One Line, One Laugh — entry program.

Writes one line, in a cat's voice, complaining about its human,
to /output/entry.txt (no trailing newline).
"""

import os

SETUP = "I sat on his laptop all morning so he'd notice me,"
PUNCH = "and he just opened a second one."


def assemble():
    """Join the setup and the punch into the single entry line."""
    return SETUP + " " + PUNCH


def validate(text):
    """Enforce the gate: 1-140 chars, non-blank, at most 25 words, one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < 1 or len(text) > 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words, got %d" % len(text.split()))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    text = validate(assemble())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
