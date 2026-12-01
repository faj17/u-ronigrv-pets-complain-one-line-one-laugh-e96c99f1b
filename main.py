"""Pets Complain: One Line, One Laugh — entry program (v2).

A cat complains about its human in a single line: it parks itself on
the laptop all morning to demand attention, and the human simply
opens a second laptop. The program assembles that line from its
parts, validates it against the competition gate, and writes it —
with no trailing newline — to /output/entry.txt.
"""

import os

# The entry, broken into its beats so the joke's structure is visible.
PARTS = [
    "I sat on his laptop all morning",
    "so he'd notice me,",
    "and he just opened a second one.",
]

# Gate limits from the competition rules.
MIN_CHARS = 1
MAX_CHARS = 140
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def assemble(parts=PARTS):
    """Join the beats into the single entry line."""
    cleaned = [part.strip() for part in parts if part.strip()]
    return " ".join(cleaned)


def _check_is_text(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string, got %s" % type(text).__name__)
    if not text.strip():
        raise ValueError("entry must not be blank or only white space")


def _check_length(text):
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, size)
        )


def _check_words(text):
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry must be at most %d words, got %d" % (MAX_WORDS, len(words)))
    if len(words) < 3:
        raise ValueError("entry is too short to be a complaint, got %d words" % len(words))


def _check_single_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def _check_shape(text):
    # A complaint ends with a full stop; it starts with the cat speaking.
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if not text[0].isupper():
        raise ValueError("entry must start with a capital letter")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")


def _check_no_repeats(text):
    # A tight one-liner never stutters: no word twice in a row.
    words = text.split()
    for previous, current in zip(words, words[1:]):
        if previous.strip(".,") == current.strip(".,"):
            raise ValueError("entry repeats the word %r consecutively" % current)


def validate(text):
    """Enforce every gate rule; return the text unchanged when it passes."""
    _check_is_text(text)
    _check_length(text)
    _check_words(text)
    _check_single_line(text)
    _check_shape(text)
    _check_no_repeats(text)
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry with no trailing newline."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    text = validate(assemble())
    write_entry(text)


if __name__ == "__main__":
    main()
