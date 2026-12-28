from unittest.mock import Mock
import pytest


@pytest.mark.parametrize("status", ["OK", 123])
def test_return_value(status):
    mock = Mock()
    mock.get_status.return_value = status
    for _ in range(3):
        assert mock.get_status() == status
