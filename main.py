#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Writes one original first-person elevator excuse to /output/entry.txt.
Python 3 standard library only; no network and no external files.
"""

import os

ENTRY = (
    "I stopped between 8 and 9 because Mr. Alvarez on 9 sends me down "
    "empty twice a day for his newspaper, and I'm an elevator, not his "
    "golden retriever."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 160


def validate_entry(text: str) -> str:
    """Return text unchanged, or raise ValueError if it breaks the gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    quote_pairs = {'"': '"', "'": "'", "“": "”", "‘": "’"}
    if len(text) >= 2 and quote_pairs.get(text[0]) == text[-1]:
        raise ValueError("entry must not be wrapped in quotation marks")
    if not text.startswith("I "):
        raise ValueError("entry must speak in the elevator's first person")
    return text


def write_entry(path: str = OUTPUT_PATH, text: str = ENTRY) -> str:
    """Validate, write, and read back the entry; return what was read."""
    validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    validate_entry(written)
    if written != text:
        raise ValueError("readback does not match the entry that was written")
    return written


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
