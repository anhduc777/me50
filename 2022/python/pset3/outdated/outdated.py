# Outdated
# Convert date from MM/DD/YYYY to YYYY-MM-DD

def main():
    while True:
        date = input("Date: ").strip()
        try:
            if "/" in date:
                parts = date.split("/")
                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])
            elif "-" in date:
                parts = date.split("-")
                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])
            else:
                month_names = {
                    "January": 1, "February": 2, "March": 3, "April": 4,
                    "May": 5, "June": 6, "July": 7, "August": 8,
                    "September": 9, "October": 10, "November": 11, "December": 12,
                }
                parts = date.split(" ")
                month = month_names.get(parts[0], 0)
                day = int(parts[1].rstrip(","))
                year = int(parts[2])

            if 1 <= month <= 12 and 1 <= day <= 31:
                print(f"{year:04d}-{month:02d}-{day:02d}")
                break
        except (ValueError, IndexError):
            continue


if __name__ == "__main__":
    main()
