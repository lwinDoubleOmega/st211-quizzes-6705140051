import pytest
from bank import BankAccount


def test_positive_deposit_returns_new_balance():
    account = BankAccount(50)
    assert account.deposit(30) == 80


@pytest.mark.parametrize("amount", [-10, 0])
def test_invalid_deposit_keeps_original_balance(amount):
    account = BankAccount(100)
    with pytest.raises(ValueError, match="Deposit must be positive"):
        account.deposit(amount)
    assert account.balance == 100


def test_withdraw_more_than_balance_raises_error():
    account = BankAccount(100)
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(101)
    assert account.balance == 100


def test_withdraw_full_balance_leaves_zero():
    account = BankAccount(100)
    account.withdraw(100)
    assert account.balance == 0
