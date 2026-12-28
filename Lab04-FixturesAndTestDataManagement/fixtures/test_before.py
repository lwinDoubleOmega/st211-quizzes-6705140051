from fixture_bank import BankAccount


def test_deposit_without_fixture():
    account = BankAccount(100)
    account.deposit(50)
    assert account.balance == 150


def test_withdraw_without_fixture():
    account = BankAccount(100)
    account.withdraw(30)
    assert account.balance == 70
