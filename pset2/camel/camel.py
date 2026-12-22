# camelCase
# Convert camel case to snake case

def main():
    variable = input("camelCase: ")
    snake_case = ""
    for char in variable:
        if char.isupper():
            snake_case += "_" + char.lower()
        else:
            snake_case += char
    print(snake_case)


if __name__ == "__main__":
    main()
