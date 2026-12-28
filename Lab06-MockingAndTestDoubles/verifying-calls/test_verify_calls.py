import pytest
from unittest.mock import Mock
def test_was_called():
    mock = Mock()
    mock.save()
    mock.save.assert_called()
def test_was_called_once():
    mock = Mock()
    mock.save()
    mock.save.assert_called_once()



def test_called_twice_instead_of_once():
    mock = Mock()
    mock.save()
    mock.save()
    with pytest.raises(AssertionError):
        mock.save.assert_called_once()


def test_called_with_arguments():
    mock = Mock()
    mock.send("Lwin", subject="Lab 6")
    mock.send.assert_called_with("Lwin", subject="Lab 6")


def test_call_count():
    mock = Mock()
    mock.log("start")
    mock.log("finish")
    assert mock.log.call_count == 2
