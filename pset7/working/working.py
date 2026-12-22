# Working 9 to 5
# Convert time from 12-hour to 24-hour format and calculate hours worked

import re
import sys


def main():
    try:
        start, end = input("Hours: ").split(" to ")
        start_hour, start_minute = convert_time(start)
        end_hour, end_minute = convert_time(end)

        if end_hour < start_hour or (end_hour == start_hour and end_minute < start_minute):
            end_hour += 24

        total_minutes = (end_hour - start_hour) * 60 + (end_minute - start_minute)
        dollars = total_minutes / 60 * float(input("Rate: "))
        print(f"${dollars:.2f}")
    except (ValueError, KeyError):
        sys.exit("Invalid input")


def convert_time(time):
    match = re.match(r"(\d{1,2}):(\d{2})\s*(AM|PM)", time.strip(), re.IGNORECASE)
    if not match:
        raise ValueError("Invalid time format")
    hour = int(match.group(1))
    minute = int(match.group(2))
    period = match.group(3).upper()

    if period == "AM":
        if hour == 12:
            hour = 0
    else:  # PM
        if hour != 12:
            hour += 12

    return hour, minute


if __name__ == "__main__":
    main()
