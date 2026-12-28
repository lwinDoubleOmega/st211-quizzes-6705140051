# ST211 – Automated Software Testing

Lwin Oo · 6705140051

192-211 Automated Software Testing · Siam University

Instructor – Arj. Duong Vu Xuan Quynh

I organized my in-class activities by lab. Each lab has its own examples, tests and notes about what I practiced.

## Lab index

| Lab | What I practiced | Original activity |
| --- | --- | --- |
| [01 – Testing fundamentals](Lab01-TestingFundamentals/) | Simple assertions, calculator tests, Arrange–Act–Assert and exceptions | 1 |
| [02 – Effective test cases](Lab02-EffectiveTestCases/) | Independent bank accounts, grade boundaries, email and age validation | 2 and 3 |
| [03 – Assertions and organization](Lab03-Assertions-Organizations/) | Collections, floats, shopping carts, markers, skips and expected failures | 3 and 4 |
| [04 – Fixtures and test data](Lab04-FixturesAndTestDataManagement/) | Setup, cleanup, scope, shared fixtures and factories | Fixture lab |
| [05 – Parameterization](Lab05-Parametrization/) | Combinations, readable case names, browser fixtures, CSV and JSON | 5 and 6 |
| [06 – Mocking and test doubles](Lab06-MockingAndTestDoubles/) | Weather, payments, emails, side effects and verifying calls | 6, 7 and 8 |
| [07 – Code coverage](Code-Coverage/) | Shipping rules, access checks and branch coverage | Coverage lab |
| [Roman numeral conversion](RomanConversion/) | Conversion, lowercase input, boundaries and invalid numerals | 1 |

## Running my tests

From the repository root, install the two test tools and run the suite.

```bash
python3 -m pip install -r requirements.txt
python3 -m pytest -q -ra
```

To focus on one lab or one group of tests, run any of these commands from the same folder.

```bash
python3 -m pytest Lab04-FixturesAndTestDataManagement -v -s
python3 -m pytest RomanConversion -v
python3 -m pytest -m smoke
python3 -m pytest -m regression
```

The [pytest settings](pytest.ini) register the markers and let the exercises share their lab modules. The normal run includes one intentional skip in Lab 03 and two expected failures in Labs 03 and 05. The lab notes explain how to reproduce the wrong total, shared-state failure and unknown marker separately.

For the coverage report, run the following commands.

```bash
cd Code-Coverage
python3 -m pytest --cov --cov-report=term-missing --cov-report=html
```

## Other coursework

- [Group projects](GroupWork/) links to our Lab 04 collaboration and bookstore midterm.
- [Quiz 01](Quizzes/quiz_01/) contains my original starter files. They only contain comments so far.
