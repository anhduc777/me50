# Home Federal Savings Bank
# If Santa Claus says "hi", then 0 dollars.
# If it starts with "S", then 20 dollars.
# Otherwise, 100 dollars.

def main():
    greeting = input("Greeting: ")
    print(f"${value(greeting)}")


def value(greeting):
    greeting = greeting.strip().lower()
    if greeting.startswith("hi"):
        return 0
    elif greeting.startswith("h"):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
