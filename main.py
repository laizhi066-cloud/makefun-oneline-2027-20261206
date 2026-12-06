"""One Line, 2027: writes one bold sentence predicting Bitcoin in 2027 to /output/entry.txt."""

# 147 characters, one sentence: inside the gate of 1-200 characters.

import os

TEXT = "By December 2027 Bitcoin trades back above $100,000, because every leverage wipeout this violent has ended the same way: new money buying the fear."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
