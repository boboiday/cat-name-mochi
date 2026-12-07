#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Your Cat's Name and Why It's Called That: One Line'.

Prints the entry line to stdout and writes exactly that line to /output/entry.txt.
Standard library only, no network access, fully deterministic.
"""

import os

# One white cat, round as the sweet it is named for -- the whole entry is
# that single observation, kept short and left to stand on its own.
ENTRY_LINE = "My cat is called Mochi \u2014 white, round and soft, exactly like the rice cake."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    print(ENTRY_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
