# NUMB3RS
# Validate IPv4 addresses

import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    try:
        parts = ip.split(".")
        if len(parts) != 4:
            return False
        for part in parts:
            if not part.isdigit():
                return False
            if len(part) > 1 and part.startswith("0"):
                return False
            num = int(part)
            if num < 0 or num > 255:
                return False
        return True
    except (ValueError, AttributeError):
        return False


if __name__ == "__main__":
    main()
