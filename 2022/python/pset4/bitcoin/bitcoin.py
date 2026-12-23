# Bitcoin Price Index
# Fetch Bitcoin price from API

import sys
import requests


def main():
    try:
        response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        data = response.json()
        price = data["bpi"]["USD"]["rate_float"]
        btc_amount = float(input("How many BTC? "))
        total = btc_amount * price
        print(f"${total:,.4f}")
    except requests.RequestException:
        sys.exit("Request failed")
    except ValueError:
        sys.exit("Invalid input")


if __name__ == "__main__":
    main()
