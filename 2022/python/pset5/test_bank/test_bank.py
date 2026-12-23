# Tests for Back to the Bank

from bank import value


def test_value():
    assert value("Hello") == 0
    assert value("hello") == 0
    assert value(" hi") == 0
    assert value("Hello there") == 0
    assert value("How you doing?") == 20
    assert value("h") == 20
    assert value("What's up?") == 100
    assert value("Hey") == 20
    assert value("Greetings!") == 100


if __name__ == "__main__":
    test_value()
    print("All tests passed!")
