# Seasons of Love
# Convert birthdate to number of minutes

import sys
from datetime import datetime


def main():
    try:
        birthdate = input("Date of Birth: ")
        birth = datetime.strptime(birthdate, "%Y-%m-%d")
        now = datetime.now()
        delta = now - birth
        minutes = int(delta.total_seconds() / 60)
        print(to_words(minutes).capitalize() + " minutes")
    except ValueError:
        sys.exit("Invalid date of birth")


def to_words(n):
    ones = [
        "", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
        "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
        "seventeen", "eighteen", "nineteen",
    ]
    tens = [
        "", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety",
    ]
    if n == 0:
        return "zero"
    elif n < 20:
        return ones[n]
    elif n < 100:
        return tens[n // 10] + (" " + ones[n % 10] if n % 10 else "")
    elif n < 1000:
        return ones[n // 100] + " hundred" + (" " + to_words(n % 100) if n % 100 else "")
    elif n < 1000000:
        return to_words(n // 1000) + " thousand" + (" " + to_words(n % 1000) if n % 1000 else "")
    else:
        return to_words(n // 1000000) + " million" + (" " + to_words(n % 1000000) if n % 1000000 else "")


if __name__ == "__main__":
    main()
