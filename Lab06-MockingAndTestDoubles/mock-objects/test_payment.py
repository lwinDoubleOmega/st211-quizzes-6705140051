from unittest.mock import Mock
from payment_service import OrderProcessor

def test_order_processing():
    fake_gateway = Mock()
    fake_gateway.change.return_value = "SUCCESS-12345"

    processor = OrderProcessor(fake_gateway)
    result = processor.process(100)
    assert result == "Order processed : SUCCESS-12345"
    fake_gateway.change.assert_called_once_with(100)
