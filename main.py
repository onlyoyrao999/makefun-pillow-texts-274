"""Pillow midnight-text entry.

Writes one funny line — the text your pillow sends you at
midnight — to /output/entry.txt for the grader to read.
The kit asks for at most 140 characters ending with a period.
"""

import os
import sys

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "u up? you flipped me to the cold side, drooled on it, "
    "then flipped me back like I'm a rental."
)


def validate(line: str) -> str:
    """Return the line if it fits the kit rules, else raise."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {MAX_CHARS}")
    if not cleaned.endswith("."):
        raise ValueError("entry must end with a period")
    return cleaned


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated line exactly, with no extra newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


def main() -> int:
    entry = validate(LINE)
    write_entry(entry)
    # Confirm what landed on disk matches the validated line.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != entry:
        raise RuntimeError("written entry does not match the validated line")
    print(f"wrote {len(entry)}-character line to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
