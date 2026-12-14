"""Write one fridge-light line to /output/entry.txt."""

import os

LINE = (
    "3:12 a.m., in my light: your wife's cold lasagna, straight from the dish. "
    "'Just evening it out.' At breakfast you'll blame your son — you evened it twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
