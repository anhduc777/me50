# PSet 6: Cash - anhduc777
# Calculate minimum number of coins

while True:
    try:
        cents = float(input("Change owed: "))
        if cents >= 0:
            break
    except ValueError:
        pass

cents = round(cents * 100)
coins = 0
coins += cents // 25
cents %= 25
coins += cents // 10
cents %= 10
coins += cents // 5
cents %= 5
coins += cents
print(coins)
