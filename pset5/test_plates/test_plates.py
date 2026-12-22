# Tests for Re-requesting a Vanity Plate

from plates import is_valid


def test_is_valid():
    assert is_valid("CS50") == True
    assert is_valid("CS50A") == True
    assert is_valid("AB12") == True
    assert is_valid("A12345") == True
    assert is_valid("CS70") == True
    assert is_valid("A") == False
    assert is_valid("AB") == True
    assert is_valid("A1") == False
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False
    assert is_valid("PIRATES3") == False
    assert is_valid("AB012") == True
    assert is_valid("AB0") == False
    assert is_valid("ABC") == True
    assert is_valid("123ABC") == False
    assert is_valid("AB123") == True
    assert is_valid("CD12") == True
    assert is_valid("CD1234") == True
    assert is_valid("CD12345") == False
    assert is_valid("CD123456") == True
    assert is_valid("CD1234567") == False
    assert is_valid("A..1") == False


if __name__ == "__main__":
    test_is_valid()
    print("All tests passed!")
