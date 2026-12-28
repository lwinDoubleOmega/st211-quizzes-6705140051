import pytest
from fixture_bank import BankAccount


@pytest.fixture
def make_account():
    def create(balance=0):
        return BankAccount(balance)

    return create


def test_new_account(make_account):
    assert make_account().balance == 0


def test_large_deposit(make_account):
    account = make_account(1000)
    account.deposit(500)
    assert account.balance == 1500


def test_multiple_accounts(make_account):
    first = make_account(100)
    second = make_account(50)
    first.withdraw(20)
    assert first.balance == 80
    assert second.balance == 50
