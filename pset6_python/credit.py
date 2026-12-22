# PSet 6: Credit - anhduc777
# Validate credit card number using Luhn algorithm

number = input("Number: ")

# Luhn algorithm
digits = [int(d) for d in number]
alt = False
total = 0
for d in reversed(digits):
    if alt:
        d *= 2
        if d > 9:
            d -= 9
    total += d
    alt = not alt

if total % 10 != 0:
    print("INVALID")
else:
    length = len(number)
    first_two = int(number[:2])
    
    if length == 15 and first_two in [34, 37]:
        print("AMEX")
    elif length == 16 and 51 <= first_two <= 55:
        print("MASTERCARD")
    elif (length == 13 or length == 16) and number[0] == '4':
        print("VISA")
    else:
        print("INVALID")
