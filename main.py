#!/usr/bin/env python3
"""One Line, 2027 -- writes a single bold prediction about gold in 2027
to /output/entry.txt. Deterministic: standard library only, no randomness,
no network, no clock, no environment dependence."""

import os

ENTRY = "In 2027, central banks will hold more gold than dollars, and the dollar will learn what it feels like to be the backup currency."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
