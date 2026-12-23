# Tests for Refueling

from fuel import convert, gauge


def test_convert():
    assert convert("1/2") == "50%"
    assert convert("3/4") == "75%"
    assert convert("1/4") == "25%"
    assert convert("0/4") == "E"
    assert convert("4/4") == "F"
    assert convert("1/4") == "25%"


def test_gauge():
    assert gauge("1/2") == "50%"
    assert gauge("3/4") == "75%"
    assert gauge("1/4") == "25%"
    assert gauge("0/4") == "E"
    assert gauge("4/4") == "F"


def test_convert_error():
    try:
        convert("1/0")
        assert False
    except ZeroDivisionError:
        assert True
    try:
        convert("5/0")
        assert False
    except ZeroDivisionError:
        assert True


if __name__ == "__main__":
    test_convert()
    test_gauge()
    test_convert_error()
    print("All tests passed!")
