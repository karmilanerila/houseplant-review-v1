#!/usr/bin/env python3
"""Houseplant review writer.

Writes the one-line review a houseplant would give its caretaker to
``entry.txt`` inside the output directory (``$MAKEFUN_OUTPUT_DIR`` when
set, otherwise ``/output``). Standard library only, fully deterministic:
the same single line is written on every run.
"""

import os

REVIEW = (
    "I have survived 47 days on one splash of tap water and the light "
    "that leaks past his laundry. My review: he means well. "
    "I am still thirsty."
)

MAX_CHARS = 199


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    text = REVIEW.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError(
            "review must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != text:
        raise ValueError("entry.txt does not match the review text")


if __name__ == "__main__":
    main()
