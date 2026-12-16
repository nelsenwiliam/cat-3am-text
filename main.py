"""Write the cat's 3 a.m. text to the entry file."""

import os

TEXT = (
    "threw up on the good rug instead of the tile two inches away. "
    "need you to know that was a choice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
