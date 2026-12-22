# Re-requesting a Vanity Plate
# Reimplement Vanity Plates from Problem Set 2 with tests

def main():
    plate = input("Vanity Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[0].isalpha() or not s[1].isalpha():
        return False
    if not s.isalnum():
        return False
    seen_number = False
    for char in s:
        if char.isdigit():
            if not seen_number:
                if char == "0":
                    return False
                seen_number = True
            elif seen_number and char.isalpha():
                return False
        else:
            if seen_number:
                pass
    return True


if __name__ == "__main__":
    main()
