"""A 3 p.m. text from an empty mug, left like a note on the desk."""

import os

TEXT = (
    "3 p.m. Your mug here — empty since lunch, loyal since nine. "
    "Printer got paper; I got a stare. Even the stapler eats. Refill?"
)


def main() -> None:
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
