import pytest
from fixture_bank import BankAccount


@pytest.fixture(scope="function")
def account():
    print("New account for each test")
    return BankAccount(100)


@pytest.fixture(scope="module")
def bank_name():
    print("Set up bank name once for this file")
    return "Student Bank"


def test_first_deposit(account, bank_name):
    assert bank_name == "Student Bank"
    account.deposit(20)
    assert account.balance == 120


def test_next_account_starts_fresh(account, bank_name):
    assert bank_name == "Student Bank"
    assert account.balance == 100


@pytest.fixture(scope="class")
def withdrawal_limit():
    print("Set up the limit once for this class")
    return 500


class TestWithdrawalLimit:
    def test_at_limit(self, withdrawal_limit):
        assert 500 <= withdrawal_limit

    def test_over_limit(self, withdrawal_limit):
        assert 501 > withdrawal_limit
