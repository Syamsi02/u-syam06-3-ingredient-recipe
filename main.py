#!/usr/bin/env python3.13
"""One line: a 3-ingredient home recipe that tastes expensive.

Cold rice, a jammy fried egg, chili crisp. The trick is patience:
press the rice flat in a ripping-hot pan and leave it completely
untouched until the bottom crisps into an amber, glass-like crust.
Cheap ingredients, restaurant crunch.
"""

LINE = (
    "Press cold rice flat in a ripping-hot pan, untouched, till the "
    "bottom turns to amber glass; crown with a jammy fried egg and "
    "chili crisp — crunch, silk, heat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
