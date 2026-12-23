# Scourgify
# Convert CSV to CSV with first, last, and house columns

import csv
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    before = sys.argv[1]
    after = sys.argv[2]
    if not before.endswith(".csv"):
        sys.exit("Not a CSV file")
    try:
        with open(before) as source:
            reader = csv.DictReader(source)
            rows = []
            for row in reader:
                parts = row["name"].split(", ")
                if len(parts) == 2:
                    rows.append({"first": parts[1].strip(), "last": parts[0].strip(), "house": row["house"]})
                else:
                    rows.append({"first": "", "last": parts[0].strip(), "house": row["house"]})
        with open(after, "w", newline="") as target:
            writer = csv.DictWriter(target, fieldnames=["first", "last", "house"])
            writer.writeheader()
            for row in rows:
                writer.writerow(row)
    except FileNotFoundError:
        sys.exit("File could not be read")


if __name__ == "__main__":
    main()
