import pytest


@pytest.mark.parametrize("user", [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
], ids=["alice_age_30", "bob_age_25"])
def test_user_has_a_name(user):
    assert user["name"].strip()
