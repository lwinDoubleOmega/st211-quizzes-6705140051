def test_empty_account(empty_account):
    assert empty_account.balance == 0


def test_funded_account(funded_account):
    assert funded_account.balance == 1000
