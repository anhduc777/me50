# Guessing Game
# Guess a random number between 1 and 100

import random


def main():
    level = get_level()
    number = random.randint(1, level)
    while True:
        try:
            guess = int(input("Guess: "))
            if guess < 0:
                continue
            elif guess == number:
                print("Just right!")
                break
            elif guess < number:
                print("Too small!")
            else:
                print("Too large!")
        except ValueError:
            pass


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level < 1:
                continue
            return level
        except ValueError:
            pass


if __name__ == "__main__":
    main()
