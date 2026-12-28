from calculator import add, subtract, multiply, divide


def test_add():
    assert add(5, 3) == 8
    assert add(-2, 2) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(15, 5) == 10
    assert subtract(0, 3) == -3


def test_multiply():
    assert multiply(4, 3) == 12
    assert multiply(8, 0) == 0


def test_divide():
    assert divide(12, 3) == 4
    assert divide(5, 2) == 2.5
