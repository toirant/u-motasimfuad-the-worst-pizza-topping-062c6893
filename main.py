#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry.

Writes one funny line pitching a terrible pizza topping to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200
characters, not only whitespace, on a single line.
"""

import os

ENTRY = (
    "New on the menu: pizza topped with soggy cereal in cold milk "
    "\u2014 it crunches, then it doesn't, and suddenly the crust "
    "is the best part."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
