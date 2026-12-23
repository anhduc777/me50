
import math
import sys

import numpy as np
import tensorflow as tf


def main():
    sentence = sys.argv[1] if len(sys.argv) > 1 else "She said, 'Hello, world!'"
    result = np.array([char_to_index(c) for c in sentence])
    print("Token indices:", result)
    mask = np.ones((len(result), len(result)))
    print("Mask:", mask)


def char_to_index(c):
    if c.isalpha():
        return ord(c.lower()) - ord('a') + 1
    return 0


if __name__ == "__main__":
    main()
