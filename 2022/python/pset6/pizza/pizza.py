# Pizza Py
# Convert CSV pizza prices to dictionary

import csv


def main():
    pizza = Menu()
    item = input("Item: ")
    if item in pizza.menu:
        print(f"${pizza.menu[item]:.2f}")


class Menu:
    def __init__(self):
        self.menu = {}
        with open("regular-menu.csv") as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.menu[row["item"]] = float(row["price"])


if __name__ == "__main__":
    main()
