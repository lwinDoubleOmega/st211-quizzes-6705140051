from unittest.mock import Mock


def test_mock_returns_configured_value():
    mock = Mock()
    mock.get_data.return_value = "fake data"
    assert mock.get_data() == "fake data"


def test_mock_accepts_any_call():
    mock = Mock()
    mock.anything()
    mock.whatever(1, 2, 3)
    mock.anything.assert_called_once()
    mock.whatever.assert_called_once_with(1, 2, 3)


def test_mock_attributes():
    mock = Mock()
    mock.some_attribute = "TestUser"
    assert mock.some_attribute == "TestUser"
