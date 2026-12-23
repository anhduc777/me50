# CS50 P-Shirt
# Put a slogan on a CS50 t-shirt

from PIL import Image
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    try:
        before = Image.open(sys.argv[1])
        overlay = Image.open("screenshot.png")
        width, height = before.size
        overlay = overlay.resize((width, height))
        before = before.convert("RGBA")
        overlay = overlay.convert("RGBA")
        before.paste(overlay, (0, 0), overlay)
        before.save(sys.argv[2])
    except (FileNotFoundError, OSError, IOError):
        sys.exit("Invalid input")


if __name__ == "__main__":
    main()
