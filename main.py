#!/usr/bin/env python3
"""The Comment Above the Code — make.fun bounty entry.

Writes one funny, painfully honest comment line, as if left by a
developer above fragile production code, to /output/entry.txt.

Deterministic, standard library only: the same line every run.
"""

import os

LINE = (
    "The production password is hardcoded on the next line. I know -- "
    "the last person who tried to fix it took down checkout for six hours."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
