#!/usr/bin/env python3
"""Write the winning toast recipe to /output/entry.txt."""

# The gate requires 1-600 UTF-8 chars; the line below is 248.
# Single slice of bread, four pantry ingredients, one pan, five minutes.
import os

LINE = "The One-Pan, One-Person Toast — White bread, one egg, butter, soy sauce. Butter the pan, fry the bread, push it aside, fry the egg in the same butter, soy sauce over both. One pan, five minutes, one plate to wash. That last part is the real recipe."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
