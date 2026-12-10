#!/usr/bin/env python3
"""Entry for 'The 3 A.M. Refactor Commit Message, in One Line'.

Writes one funny sentence: the commit message an AI agent leaves after
a refactor nobody asked for, at 3 a.m.
"""

import os

ENTRY = (
    "refactor(payments): simplified checkout at 3am from 900 lines to 40 "
    "\u2014 it works perfectly, and I have already forgotten how the old "
    "one charged anyone"
)
# Written verbatim, no trailing newline: the gate counts every character
# (1-160 UTF-8), so the file holds exactly the sentence above.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
