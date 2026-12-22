# Deep Thought
# "Nine?" asked the little girl. "Nothing," thought carefully.
# "Nine." said the girl. "Eight?" asked the girl.

def main():
    answer = input("What is the answer to the Great Question of Life, the Universe and Everything? ")
    answer = answer.strip()
    if answer in ("42", "forty-two", "forty two"):
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()
