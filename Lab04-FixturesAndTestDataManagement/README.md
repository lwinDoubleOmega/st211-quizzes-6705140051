# Lab 04 – Fixtures and test data

I wanted the deposit and withdrawal tests to start with the same balance. I also wanted each test to have its own account. I used fixtures to set up the data and practiced choosing when pytest should create and clean up each object.

**My test run — 25 passed** with Python 3.13.1 and pytest 9.1.1.

## What I tested

| Folder | What I practiced | Passed |
| --- | --- | ---: |
| [fixtures](fixtures/) | Compared the same two bank tests before and after using a fixture | 4 |
| [setup-and-teardown](setup-and-teardown/) | Created and removed a file, then opened and closed an in-memory SQLite database | 4 |
| [fixture-scope](fixture-scope/) | Compared function, class, module and session setup | 6 |
| [sharing-fixtures](sharing-fixtures/) | Used accounts and sample users from one `conftest.py` across two files | 5 |
| [factory-fixtures](factory-fixtures/) | Created several accounts and users with different starting values | 6 |

## Why the balance starts at 100 twice

In [test_before.py](fixtures/test_before.py), I created the account inside each test. In [test_after.py](fixtures/test_after.py), pytest supplies it when a test requests `account`.

```python
@pytest.fixture
def account():
    return BankAccount(100)

def test_withdraw(account):
    account.withdraw(30)
    assert account.balance == 70
```

The deposit test ends at 150. The withdrawal test still ends at 70 because the default fixture scope is function. If I reused the changed account, withdrawing 30 after the deposit would give 120.

## How often setup ran

I used `-s` to see the setup messages from [test_scope.py](fixture-scope/test_scope.py) and [test_session.py](fixture-scope/test_session.py).

| Scope | Fixture | Setup messages I saw | Reason |
| --- | --- | ---: | --- |
| Function | `account` | 2 | Two tests each requested a fresh account |
| Class | `withdrawal_limit` | 1 | Both tests belong to the same class |
| Module | `bank_name` | 1 | Both tests use it in the same file |
| Session | `sample_rates` | 1 | Both conversions ran in one pytest session |

## Setup and cleanup

```mermaid
flowchart LR
    A["Create notes.txt"] --> B["yield file"] --> C["Test reads the file"] --> D["Remove notes.txt"]
```

The [file fixture](setup-and-teardown/test_teardown.py) uses `tmp_path`. I saw the create and remove messages twice, once for each test. The [database fixture](setup-and-teardown/test_db_style.py) closes its connection in `finally` so cleanup still runs if a check fails.

## When I used a factory

The [account factory](factory-fixtures/test_factory.py) lets me choose the balance each time I call it.

```python
first = make_account(100)
second = make_account(50)
first.withdraw(20)
assert first.balance == 80
assert second.balance == 50
```

The user factory also keeps track of the accounts it creates. In the three-user case, I saw `Closed 3 test accounts` after the test.

## How I ran it

From this folder, the second command ran 16 tests and showed the setup and cleanup messages.

```bash
python3 -m pytest -q
python3 -m pytest -q -s fixture-scope setup-and-teardown factory-fixtures
```

I use a regular fixture for one starting account and a factory when one test needs several. For setup shared across files, I put the fixtures in [conftest.py](sharing-fixtures/conftest.py). I also used shared accounts in our [Lab 04 group work](https://github.com/lwinDoubleOmega/lab04-Edamame).
