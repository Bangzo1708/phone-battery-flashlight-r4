#!/usr/bin/env python3
"""Entry for the make.fun bounty "What Your Phone Battery Really Thinks of You".

Writes one deadpan line, in the voice of a phone battery at its last 3%,
to /output/entry.txt. Standard library only, fully deterministic: the same
line is written on every run, with no randomness, clock, or environment
input influencing the text.
"""

import os
import sys

# The chosen line (Variant A in CANDIDATES.md): one specific everyday detail
# does all the work, and the battery's judgment is implied, never explained.
LINE = "3%. You used me as a flashlight to find the charger you were already sitting on."

MAX_WORDS = 25
MAX_CHARS = 200


def validate(line):
    """Raise ValueError unless the line obeys the brief's hard limits."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"line has {len(words)} words, limit is {MAX_WORDS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line has {len(line)} characters, limit is 1-{MAX_CHARS}")
    # The brief caps the entry at 200 UTF-8 characters; check the encoded
    # byte length too so a future edit with multibyte characters cannot
    # slip past the character count while breaking the byte budget.
    utf8_len = len(line.encode("utf-8"))
    if utf8_len > MAX_CHARS:
        raise ValueError(f"line is {utf8_len} UTF-8 bytes, limit is {MAX_CHARS}")


def output_path():
    """Primary path is /output/entry.txt.

    Only the file inside /output is written; the /output directory itself is
    never created, removed, or chmodded (in the grader it is a mount owned by
    another user). When /output does not exist (local testing), fall back to
    ./output/entry.txt next to the working directory.
    """
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main():
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
