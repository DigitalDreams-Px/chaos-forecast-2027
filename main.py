#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast entry.

Stdlib only, no network. Writes a single vivid, specific forecast line
(<=140 chars) to /output/entry.txt.
"""

import os

LINE = (
    "March 2027: the food-bank queue wraps round the car park, the "
    "mortgage board ticks past 9%, and the boss says, \"Friday, "
    "everyone's gone.\""
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
