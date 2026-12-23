# Making Faces
# Convert emojis to text faces

def main():
    user_input = input("Input: ")
    result = user_input.replace(":(", "🙂").replace(":)", "🙁")
    print(result)

if __name__ == "__main__":
    main()
