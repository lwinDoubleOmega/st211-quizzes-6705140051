# Lab 04 – Fixtures and test data

I used a bank account with a starting balance of 100 to compare repeated setup with a fixture. If one test deposits 50, the next withdrawal test should still start with 100.

| Exercise | What I practiced |
| --- | --- |
| [Before and after](fixtures/) | Moved the repeated account setup into a fixture. |
| [Setup and teardown](setup-and-teardown/) | Created a temporary notes file, read it and removed it after the test. Each database test opens its own in-memory SQLite database and closes it afterward. |
| [Fixture scope](fixture-scope/) | Compared function, class, module and session scope using setup messages. |
| [Sharing fixtures](sharing-fixtures/) | Used the same funded account fixture in two files through `conftest.py`. |
| [Factory fixtures](factory-fixtures/) | Created two accounts in one test, then created users with a default or custom role and tracked them for cleanup. |

## Running the tests

```bash
python3 -m pytest -v
python3 -m pytest -s fixture-scope setup-and-teardown factory-fixtures
```

With `-s` I can see how many times setup runs and when cleanup happens. I use a fresh account for each test because a deposit changes its balance. I can reuse the same bank name throughout a file.

My [Lab 04 group work](https://github.com/lwinDoubleOmega/lab04-Edamame) also includes shared account fixtures and our collaboration notes.
