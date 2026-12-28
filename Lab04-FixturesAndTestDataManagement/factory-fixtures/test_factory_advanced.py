import pytest


@pytest.fixture
def make_user():
    created_users = []

    def create(name, role="user"):
        user = {"name": name, "role": role, "active": True}
        created_users.append(user)
        return user

    yield create

    for user in created_users:
        user["active"] = False
    print(f"Closed {len(created_users)} test accounts")


def test_default_role(make_user):
    user = make_user("Min")
    assert user["role"] == "user"


def test_custom_role(make_user):
    user = make_user("Lwin", role="admin")
    assert user["role"] == "admin"


def test_many_users(make_user):
    users = [make_user(name) for name in ["Lwin", "Min", "May"]]
    assert [user["name"] for user in users] == ["Lwin", "Min", "May"]
    assert all(user["active"] for user in users)
