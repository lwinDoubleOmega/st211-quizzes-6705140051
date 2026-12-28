from calculator import add


def test_wrong_total():
    result = add(2, 2)
    assert result == 5
