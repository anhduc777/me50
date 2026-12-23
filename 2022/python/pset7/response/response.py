# Response Validation
# Parse and validate email addresses

import re


def main():
    print(parse(input("Email: ")))


def parse(email):
    match = re.match(r'^(.+?)@(.+)$', email)
    if match:
        name, domain = match.groups()
        return f"{name} {domain}"
    return email


if __name__ == "__main__":
    main()
