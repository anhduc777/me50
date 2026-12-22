# PSet 6: Mario (More) - anhduc777
# Print a full pyramid

n = int(input("Height: "))
for i in range(n):
    print(' ' * (n - i - 1) + '#' * (i + 1) + '  ' + '#' * (i + 1))
