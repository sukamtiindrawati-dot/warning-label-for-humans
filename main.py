#!/usr/bin/env python3
"""Warning Label for Humans: One Line, Big Laugh.

Writes a single-line safety warning label for human beings to
/output/entry.txt. The label must be 1-160 characters of UTF-8 text.
"""

import os

LINE = (
    "WARNING: This human may suddenly remember an embarrassing moment "
    "from 2009, go quiet for an hour, then blame it on the weather."
)


def main() -> None:
    # Gate: the sealed scorer only accepts UTF-8 text of 1-160
    # characters, not only white space, on a single line.
    if not (1 <= len(LINE) <= 160):
        raise SystemExit(f"entry is {len(LINE)} chars, must be 1-160")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not LINE.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
