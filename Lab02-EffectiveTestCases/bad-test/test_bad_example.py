from bank import BankAccount


def test_everything_together():
    # If this fails, the last balance alone cannot tell me which step went wrong.
    account = BankAccount(100)
    account.deposit(50)
    account.withdraw(30)
    account.deposit(20)
    assert account.balance == 140
