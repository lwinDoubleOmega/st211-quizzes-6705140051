import pytest
from fixture_bank import BankAccount


@pytest.fixture
def empty_account():
    return BankAccount()


@pytest.fixture
def funded_account():
    return BankAccount(1000)


@pytest.fixture
def sample_users():
    return [{"name": "Lwin", "role": "admin"}, {"name": "Min", "role": "user"}]
