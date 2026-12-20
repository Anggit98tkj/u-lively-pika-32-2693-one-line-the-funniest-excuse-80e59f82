"""Write a one-line excuse for calling in sick to /output/entry.txt."""

import os

LINE = (
    "Sorry boss, I can't come in: my fever's so high I just tried to "
    "log into the fridge and thanked the microwave for the meeting invite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
