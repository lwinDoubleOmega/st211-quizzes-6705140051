from unittest.mock import Mock


def triple(x):
    return x * 3


def test_side_effect_function():
    mock = Mock()
    mock.calculate.side_effect = triple
    assert mock.calculate(5) == 15
    assert mock.calculate(2) == 6


def test_fixed_result():
    mock = Mock()
    mock.calculate.return_value = 10
    assert mock.calculate(5) == 10
    assert mock.calculate(2) == 10
