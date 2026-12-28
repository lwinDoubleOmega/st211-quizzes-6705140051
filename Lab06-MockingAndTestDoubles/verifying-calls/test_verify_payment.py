from unittest.mock import Mock
import pytest
from payment import OrderProcessor, paymentGateway


def test_charge_correct_amount():
    gateway = Mock(spec=paymentGateway)
    gateway.charge.return_value = "OK"
    processor = OrderProcessor(gateway)
    assert processor.process(250) == "Order processed: OK"
    gateway.charge.assert_called_once_with(250)


@pytest.mark.parametrize("amount", [0, -10])
def test_invalid_amount_does_not_charge(amount):
    gateway = Mock(spec=paymentGateway)
    processor = OrderProcessor(gateway)
    with pytest.raises(ValueError, match="Amount must be positive"):
        processor.process(amount)
    gateway.charge.assert_not_called()
