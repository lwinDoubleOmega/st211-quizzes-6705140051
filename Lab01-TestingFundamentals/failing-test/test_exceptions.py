import pytest
from calculator import divide


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(20, 0)


def test_divide_by_zero_message():
    with pytest.raises(ValueError, match="^Cannot divide by zero$"):
        divide(5, 0)
