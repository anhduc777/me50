# Emojize
# Replace words with emoji codes

def main():
    text = input("Input: ")
    print(convert(text))


def convert(text):
    return text.replace(":)", "🙂").replace(":(", "🙁")


if __name__ == "__main__":
    main()
