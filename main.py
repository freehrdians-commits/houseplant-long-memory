#!/usr/bin/env python3
"""The Houseplant's Long Memory — one-line entry.

Writes the houseplant's note for the person who forgot to water it
to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Standard library only.
"""

import os

LINE = "Thank you for remembering me today \u2014 my lowest leaf has been keeping the date for you."

ENTRY_FILE = "entry.txt"


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, "entry line out of gate range"
    assert LINE.strip(), "entry line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILE)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
