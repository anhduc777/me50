# Frank, Ian and Glen's Letters
# Filter text to only include specified letters

import sys

def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python figlet.py <text> <font>")
    text = sys.argv[1]
    font = sys.argv[2]
    from pyfiglet import Figlet
    fig = Figlet(font=font)
    print(fig.renderText(text))


if __name__ == "__main__":
    main()
