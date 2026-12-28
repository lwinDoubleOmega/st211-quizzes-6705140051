from bank import BankAccount


def test_shared_account_example():
    # This used to depend on test_deposit running before test_withdraw.
    shared_account = BankAccount(100)
    shared_account.deposit(50)
    assert shared_account.balance == 150

    shared_account.withdraw(30)
    assert shared_account.balance == 120
