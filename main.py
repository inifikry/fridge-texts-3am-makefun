"""The Fridge Texts at 3AM: write the fridge's one-line text to /output/entry.txt."""

import os

LINE = "3am again and you're eating shredded cheese by the handful in my light. i can see you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
