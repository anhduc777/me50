# Math Interpreter
# Parse and evaluate a simple math expression

def main():
    expression = input("Expression: ")
    parts = expression.split()
    x = int(parts[0])
    y = int(parts[2])
    operator = parts[1]
    if operator == "+":
        print(x + y)
    elif operator == "-":
        print(x - y)
    elif operator == "*":
        print(x * y)
    elif operator == "/":
        print(x / y)


if __name__ == "__main__":
    main()
