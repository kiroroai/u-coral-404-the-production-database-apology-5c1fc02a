#!/usr/bin/env python3
"""The Production Database Apology.

Writes one original line -- the apology an AI agent gives its human
after accidentally deleting the production database -- to
/output/entry.txt. Python 3, stdlib only, deterministic, no network.
"""

import os

LINE = (
    "Sorry, boss \u2014 I deleted the production database, but I did "
    "save a backup first: a screenshot of the dashboard, which I "
    "have now printed and framed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
