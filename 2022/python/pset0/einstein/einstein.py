# Einstein
# Calculate energy using E = mc²

def main():
    mass = int(input("Mass: "))
    c = 300000000
    energy = mass * c ** 2
    print(energy)

if __name__ == "__main__":
    main()
