"""Write one fridge-light line to /output/entry.txt."""

import os
import sys

LINE = (
    "3:12 a.m., in my light: your wife's cold lasagna, straight from the dish. "
    "'Just evening it out.' At breakfast you'll blame your son — you evened it twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


def verify() -> None:
    """Print the line and its character count; confirm it fits the 1-160 gate."""
    count = len(LINE)
    print(LINE)
    print(f"{count} characters")
    if 1 <= count <= 160:
        print("within the 1-160 character gate")
    else:
        print("OUTSIDE the 1-160 character gate")


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify()
    else:
        main()
