# Little Professor
# Generate arithmetic problems for kids

from random import randint


def main():
    level = get_level()
    score = 0
    for _ in range(10):
        while True:
            tries = 0
            n1 = generate(level)
            n2 = generate(level)
            result = n1 + n2
            while tries < 3:
                try:
                    guess = int(input(f"{n1} + {n2} = "))
                    if guess == result:
                        print("Correct!")
                        score += 1
                        break
                    else:
                        print("Incorrect!")
                        tries += 1
                        if tries < 3:
                            print(f"Try again: {n1} + {n2} = ")
                except ValueError:
                    tries += 1
                    if tries < 3:
                        print(f"Try again: {n1} + {n2} = ")
            break
    print(f"Score: {score}/10")


def generate(level):
    if level == 1:
        return randint(0, 9)
    elif level == 2:
        return randint(10, 99)
    else:
        return randint(100, 999)


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if 1 <= level <= 3:
                return level
        except ValueError:
            pass


if __name__ == "__main__":
    main()
