# CS50 Shirtificate
# Create a personalized CS50 shirt

from PIL import Image
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    try:
        before = Image.open("shirt.png")
        text_img = Image.new("RGBA", before.size, (0, 0, 0, 0))
        name = sys.argv[1].strip()
        from PIL import ImageDraw, ImageFont
        draw = ImageDraw.Draw(text_img)
        try:
            font = ImageFont.truetype("arial.ttf", 40)
        except IOError:
            font = ImageFont.load_default()
        bbox = draw.textbbox((0, 0), f"{name} wearing CS50 shirt", font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (before.width - text_width) // 2
        y = before.height // 2 - text_height // 2
        draw.text((x, y), f"{name} wearing CS50 shirt", fill=(255, 255, 255), font=font)
        before = before.convert("RGBA")
        text_img = text_img.convert("RGBA")
        before.paste(text_img, (0, 0), text_img)
        before.save(sys.argv[2])
    except (FileNotFoundError, OSError, IOError):
        sys.exit("Invalid input")


if __name__ == "__main__":
    main()
