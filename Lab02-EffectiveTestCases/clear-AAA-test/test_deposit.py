from bank import BankAccount


def test_deposit_increases_balance():
    # Arrange
    account = BankAccount(100)

    # Act
    account.deposit(50)

    # Assert
    assert account.balance == 150
