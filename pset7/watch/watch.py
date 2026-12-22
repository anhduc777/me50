# Watch on YouTube
# Extract YouTube video ID from URL

import re
import sys


def main():
    print(convert(input("HTML: ")))


def convert(html):
    match = re.search(r'<iframe[^>]*src="[^"]*youtube\.com/embed/([^"]+)"', html)
    if match:
        return f"https://youtu.be/{match.group(1)}"
    else:
        return None


if __name__ == "__main__":
    main()
