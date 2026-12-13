#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — entry.

Writes exactly one line, 150 characters, to /output/entry.txt: the
fridge light's confession about what it saw at 3 a.m. Also prints
the line.
"""
import os

LINE = (
    "3 a.m. and you're eating Tuesday's cold meatloaf — 'just checking "
    "it didn't go bad' — and at breakfast you'll blame Dad, but I saw "
    "you lick the plate."
)

assert "\n" not in LINE and len(LINE) <= 160  # one line, within the limit


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
