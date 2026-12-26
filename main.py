#!/usr/bin/env python3
"""Write the umbrella's excuse to /output/entry.txt."""

import os

ENTRY = (
    "I flipped inside out because at the bus stop you aimed me into the "
    "gust like a satellite dish, and my contract covers rain falling down, "
    "not weather arriving sideways."
)


def main() -> None:
    # Keep this soggy confession to a single line that respects the length limit.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
