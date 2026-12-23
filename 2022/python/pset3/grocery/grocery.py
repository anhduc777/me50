# Grocery List
# Track grocery items and count occurrences

def main():
    grocery = {}
    while True:
        try:
            item = input().strip().upper()
            if item in grocery:
                grocery[item] += 1
            else:
                grocery[item] = 1
        except EOFError:
            break
    for item in sorted(grocery.keys()):
        print(f"{grocery[item]} {item}")


if __name__ == "__main__":
    main()
