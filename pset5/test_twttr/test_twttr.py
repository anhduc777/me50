# Tests for Testing my twttr

from twttr import shorten


def test_shorten():
    assert shorten("hello") == "hll"
    assert shorten("HELLO") == "HLL"
    assert shorten("Python") == "Pythn"
    assert shorten("aeiou") == ""
    assert shorten("AEIOU") == ""
    assert shorten("") == ""
    assert shorten("cse50") == "c50"
    assert shorten("rhythm") == "rhythm"


if __name__ == "__main__":
    test_shorten()
    print("All tests passed!")
