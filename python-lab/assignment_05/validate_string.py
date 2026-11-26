"""Assignment 5: check that every character is an English letter or a digit."""

import re


def is_valid(text):
    # fullmatch checks the entire string. The + requires at least one character.
    return re.fullmatch(r"[a-zA-Z0-9]+", text) is not None


if __name__ == "__main__":
    text = input("Enter a string: ")
    if is_valid(text):
        print("Valid: the string contains only English letters and digits.")
    else:
        print("Invalid: enter at least one character using only A-Z, a-z or 0-9.")
