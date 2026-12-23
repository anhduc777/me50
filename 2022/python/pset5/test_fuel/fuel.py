# Refueling
# Reimplement Fuel Gauge from Problem Set 3 with tests

def main():
    while True:
        try:
            fuel = input("Fraction: ")
            x, y = fuel.split("/")
            x = int(x)
            y = int(y)
            if y == 0:
                continue
            if x < 0 or x > y:
                continue
            percentage = round(x / y * 100)
            print(convert(percentage))
            break
        except (ValueError, ZeroDivisionError):
            continue


def convert(fraction):
    try:
        x, y = fraction.split("/")
        x = int(x)
        y = int(y)
        if y == 0:
            raise ZeroDivisionError
        if x < 0 or x > y:
            raise ValueError
        percentage = round(x / y * 100)
        if percentage <= 1:
            return "E"
        elif percentage >= 99:
            return "F"
        else:
            return f"{percentage}%"
    except (ValueError, ZeroDivisionError):
        raise


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
