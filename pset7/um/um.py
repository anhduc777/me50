# Regular, um, Expressions
# Replace "um" (as a standalone word, case-insensitive) with ""

import re
import sys


def main():
    print(reduce(input("Text: ")))


def reduce(text):
    return re.sub(r'\b[uU][mM]\b', '', text).strip()


if __name__ == "__main__":
    main()
