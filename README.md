# ST211 – Automated Software Testing

**Lwin Oo · 6705140051**

192-211 Automated Software Testing · Siam University

Instructor – Arj. Duong Vu Xuan Quynh

I organized my in-class work into seven Python testing labs and a Roman numeral converter. Each lab has its own README with the examples I tried, the commands I used and the results I got.

## Lab guide and test results

I ran the full suite from the repository root with Python 3.13.1. I got the same results with pytest 9.1.1 and 9.2.0. Of **232 tests collected**, **229 passed**, **1 was skipped** and **2 failed as expected**.

| Lab | What I practiced | Original activity | Passed |
| --- | --- | --- | ---: |
| [01 – Testing fundamentals](Lab01-TestingFundamentals/) | Split a calculator test into Arrange, Act and Assert, then checked division by zero. | 1 | 14 |
| [02 – Effective test cases](Lab02-EffectiveTestCases/) | Ran a withdrawal on its own, checked grade boundaries and tried valid and invalid inputs. | 2 and 3 | 25 |
| [03 – Assertions and organization](Lab03-Assertions-Organizations/) | Compared floats, grouped cart tests and used smoke and regression markers. | 3 and 4 | 18 |
| [04 – Fixtures and test data](Lab04-FixturesAndTestDataManagement/) | Shared setup, compared fixture scopes and cleaned up files and database connections. | Fixture lab | 25 |
| [05 – Parameterization](Lab05-Parametrization/) | Combined inputs, named individual cases and loaded test data from CSV and JSON. | 5 and 6 | 57 |
| [06 – Mocking and test doubles](Lab06-MockingAndTestDoubles/) | Controlled weather results and checked email calls, payments and retries. | 6, 7 and 8 | 36 |
| [07 – Code coverage](Code-Coverage/) | Compared two sets of shipping and access tests, then changed one operator to see which tests caught it. | Coverage lab | 15 |
| [Roman numeral conversion](RomanConversion/) | Traced the conversion of XIV and checked valid, mixed-case and invalid inputs. | 1 | 39 |

Lab 03 skips a future feature and marks one deliberately incorrect assertion as an expected failure. In Lab 05, only the `known_bug` row expects the wrong result for 5 squared. I use `-ra` to see the reasons for all three results.

## Running the tests

I use [pytest and pytest-cov](requirements.txt). From the repository root, these commands create a virtual environment on macOS or Linux, install the dependencies and run the full suite.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m pytest -q -ra
```

### Run one lab

Each command starts from the repository root. I use `-v` to see the test names and `-s` in Lab 04 to see when setup and cleanup happen.

```bash
python3 -m pytest Lab01-TestingFundamentals -v
python3 -m pytest Lab02-EffectiveTestCases -v
python3 -m pytest Lab03-Assertions-Organizations -v -ra
python3 -m pytest Lab04-FixturesAndTestDataManagement -v -s
python3 -m pytest Lab05-Parametrization -v -ra
python3 -m pytest Lab06-MockingAndTestDoubles -v
python3 -m pytest Code-Coverage -v
python3 -m pytest RomanConversion -v
```

### Select tests by purpose

I registered the markers in [pytest.ini](pytest.ini). The two smoke tests check a new cart and a basic checkout. The regression test checks that adding two pens at 5 each gives a total of 10, even though the names are identical.

```bash
python3 -m pytest -q -m smoke
python3 -m pytest -q -m regression
```

## Coverage results

I ran the coverage report from the Lab 07 folder so pytest-cov would use the [lab settings](Code-Coverage/.coveragerc). The minimum combined coverage is 80%.

```bash
cd Code-Coverage
python3 -m pytest -q --cov --cov-report=term-missing --cov-report=html
```

| Module | Statements covered | Branches covered |
| --- | ---: | ---: |
| [shipping.py](Code-Coverage/shipping.py) | 11/11 | 6/6 |
| [access.py](Code-Coverage/access.py) | 5/5 | 2/2 |
| **Total for Lab 07** | **16/16 (100%)** | **8/8 (100%)** |

Open `htmlcov/index.html` in the lab folder to see the report. The [Lab 07 comparison](Code-Coverage/README.md) also shows what the smaller test sets missed.

## Repository structure

```text
st211-quizzes-6705140051/
├── Lab01-TestingFundamentals/
├── Lab02-EffectiveTestCases/
├── Lab03-Assertions-Organizations/
├── Lab04-FixturesAndTestDataManagement/
├── Lab05-Parametrization/
├── Lab06-MockingAndTestDoubles/
├── Code-Coverage/
├── RomanConversion/
├── Quizzes/
│   └── quiz_01/
├── GroupWork/
├── pytest.ini
├── requirements.txt
└── README.md
```

## Other coursework

- [Quiz 01](Quizzes/quiz_01/) contains my original starter files. They only contain comments so far.
- For Lab 04, I worked on the bank account, shared fixtures and Git ignore rules. [Edamame group repository](https://github.com/lwinDoubleOmega/lab04-Edamame)
- The bookstore midterm includes the bug investigation, tests and reports. [My project](https://github.com/lwinDoubleOmega/st211-midterm-Edamame) · [Team repository](https://github.com/Reka1X/st211-midterm-Edamame)

The [group work guide](GroupWork/) links the projects to the course exercises. Each project has its own test suite, separate from the results above.

## What I learned

In Lab 02, I expected a balance of 120 after withdrawing 30. When I ran the withdrawal alone, I got 70. The test had been relying on a deposit from another test. That made it clear why I needed to set up the starting balance for each case.

In Lab 07, both access suites reached 100% coverage. When I changed `and` to `or` in a temporary copy, the two original tests still passed. The extra cases for an inactive admin and an active user both failed. Now when I review a test, I ask what mistake it would catch and which input would show it.
