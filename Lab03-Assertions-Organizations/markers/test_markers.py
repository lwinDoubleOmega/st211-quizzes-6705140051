import pytest
from shopping import ShoppingCart


@pytest.mark.smoke
def test_new_cart():
    cart = ShoppingCart()
    assert cart.count() == 0


@pytest.mark.smoke
def test_critical_checkout():
    cart = ShoppingCart()
    cart.add_item("Book", 100)
    assert cart.total() == 100


@pytest.mark.slow
def test_total_for_large_order():
    cart = ShoppingCart()
    for number in range(1000):
        cart.add_item(f"Book {number}", 50)
    assert cart.total() == 50000


@pytest.mark.regression
def test_cart_total_keeps_both_items_with_same_name():
    cart = ShoppingCart()
    cart.add_item("Pen", 5)
    cart.add_item("Pen", 5)
    assert cart.total() == 10
