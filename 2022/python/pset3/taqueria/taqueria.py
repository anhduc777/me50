# Felipe's Taqueria
# Menu-based taqueria calculator

def main():
    menu = {
        "Baja Taco": 4.25,
        "Burrito": 7.50,
        "Bowl": 8.50,
        "Nachos": 11.00,
        "Quesadilla": 8.50,
        "Super Burrito": 8.50,
        "Super Tacos": 8.50,
        "Taco": 3.00,
    }
    total = 0.0
    while True:
        try:
            item = input("Item: ").strip()
            if item in menu:
                total += menu[item]
                print(f"Total: ${total:.2f}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
