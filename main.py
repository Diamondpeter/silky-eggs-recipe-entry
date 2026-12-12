"""Silky eggs on toast: three ingredients, one small trick.

The trick is a spoon of water whisked into the eggs and the lowest
possible heat, stirred slowly until the eggs turn to glossy silk.
"""

import os

LINE = (
    "Eggs, smoked paprika, sourdough: whisk eggs with a spoon of water, "
    "stir low and slow to glossy silk, pile on crisp toast, dust with paprika."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
