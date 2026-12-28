def test_funded_account_withdraw(funded_account):
    funded_account.withdraw(300)
    assert funded_account.balance == 700


def test_user_count(sample_users):
    assert len(sample_users) == 2


def test_first_user_is_admin(sample_users):
    assert sample_users[0]["role"] == "admin"
