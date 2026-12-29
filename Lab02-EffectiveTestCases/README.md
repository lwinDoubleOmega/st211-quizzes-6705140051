# Lab 02 – Effective test cases

I used the same bank account in several exercises. The withdrawal test passed when I ran both tests together and failed when I ran it alone. I wanted to work out why the order mattered and how to make each case repeatable.

**My test run — 25 passed** with Python 3.13.1 and pytest 9.1.1. I ran the shared-account demonstration separately.

## How I organized the exercises

| Folder | What I tried | Passed |
| --- | --- | ---: |
| [bad-test](bad-test/) | Three transactions with a single final balance check | 1 |
| [clear-AAA-test](clear-AAA-test/) | One deposit with a separate setup, action and assertion | 1 |
| [test-independence](test-independence/) | A transaction sequence and two tests with fresh accounts | 3 |
| [descriptive-test-names](descriptive-test-names/) | Deposits, invalid amounts, overdrafts and withdrawing the full balance | 5 |
| [boundary-values](boundary-values/) | Grade changes and scores outside the valid range | 7 |
| [positive-negative-testing](positive-negative-testing/) | Four valid and four invalid email or age cases | 8 |

## Why I got two different balances

In [dependent_example.py](test-independence/dependent_example.py), both tests use one account created with a balance of 100.

```mermaid
flowchart LR
    A["Start with 100"] --> B["Deposit 50"] --> C["Withdraw 30"] --> D["120 · passes"]
    A --> E["Run withdrawal alone"] --> F["70 · expected 120"]
```

I ran these commands from this folder.

```bash
python3 -m pytest -q
python3 -m pytest -q test-independence/dependent_example.py
python3 -m pytest -q test-independence/dependent_example.py::test_withdraw
```

The example produced **2 passed** together. The last command produced **1 failed** with `assert 70 == 120`. I could reproduce the failure by leaving out the deposit.

In [test_dependencies.py](test-independence/test_dependencies.py), I set up the starting balance inside each test.

```python
def test_withdraw_independent():
    account = BankAccount(100)
    account.withdraw(30)
    assert account.balance == 70
```

When I need both transactions, I keep them in [one scenario](test-independence/test_bank.py) and check the balance after each step. That way I know which transaction first gave the wrong result.

## Picking boundary values

I checked the points where [letter_grade](boundary-values/grade.py) changes its answer.

| Scores | Results I checked |
| --- | --- |
| −1 and 0 | `ValueError` and F |
| 59 and 60 | F and C |
| 69 and 70 | C and B |
| 79 and 80 | B and A |
| 100 and 101 | A and `ValueError` |

If the A rule changes from `>= 80` to `> 80`, a score of 90 still passes. The test at 80 catches the change.

## What I learned

For negative tests, I check how the function rejects the input. An age of −5 raises `ValueError`, while `"twenty"` raises `TypeError`. In the [bank tests](descriptive-test-names/test_named.py), I also check the balance after a rejected deposit or withdrawal. An error message alone could hide a change to the account.
