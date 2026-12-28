from unittest.mock import Mock, call
import pytest
from retry import charge_with_retry


def test_payment_works_on_third_try():
    gateway = Mock()
    gateway.charge.side_effect = [ConnectionError(), ConnectionError(), "OK"]
    assert charge_with_retry(gateway, 150) == "OK"
    assert gateway.charge.call_args_list == [call(150), call(150), call(150)]


def test_stop_after_two_failed_attempts():
    gateway = Mock()
    gateway.charge.side_effect = ConnectionError("Offline")
    with pytest.raises(ConnectionError, match="Offline"):
        charge_with_retry(gateway, 150, max_attempts=2)
    assert gateway.charge.call_count == 2


def test_success_stops_retrying():
    gateway = Mock()
    gateway.charge.return_value = "OK"
    assert charge_with_retry(gateway, 150) == "OK"
    gateway.charge.assert_called_once_with(150)


def test_zero_attempts_is_invalid():
    gateway = Mock()
    with pytest.raises(ValueError, match="At least one attempt"):
        charge_with_retry(gateway, 150, max_attempts=0)
    gateway.charge.assert_not_called()
