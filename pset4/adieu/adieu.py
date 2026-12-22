# Adieu, Adieu
# List names with proper English conjunctions

from pyfiglet import Figlet
from random import choice

def main():
    names = []
    try:
        while True:
            names.append(input("Name: "))
    except EOFError:
        pass
    output = adieu_adieu(names)
    print(output)


def adieu_adieu(names):
    if len(names) == 0:
        return ""
    elif len(names) == 1:
        return f"Adieu, adieu, to {names[0]}"
    elif len(names) == 2:
        return f"Adieu, adieu, to {names[0]} and {names[1]}"
    else:
        return f"Adieu, adieu, to {', '.join(names[:-1])}, and {names[-1]}"


if __name__ == "__main__":
    main()
