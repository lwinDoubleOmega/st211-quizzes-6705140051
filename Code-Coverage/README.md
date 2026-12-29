# Lab 07 – Code coverage

I ran two sets of tests for shipping and two for access control. Both access suites reached 100% coverage. I wanted to see if they would catch the same mistake, so I tried changing one operator in a temporary copy.

**My regular run — 15 passed** with Python 3.13.1, pytest 9.1.1, pytest-cov 7.1.0 and coverage.py 7.17.3. Across [shipping.py](shipping.py) and [access.py](access.py), the tests covered all 16 statements and all 8 branches.

## My coverage results

I measured each test file against its own module. Statement coverage counts executable statements that ran. Branch coverage counts the possible exits from decisions that the tests took.

| Test file | Passed | Statements | Branches | Combined |
| --- | ---: | ---: | ---: | ---: |
| [test_shipping.py](test_shipping.py) | 2 | 8/11 · 73% | 4/6 · 67% | 71% |
| [test_shipping_complete.py](test_shipping_complete.py) | 7 | 11/11 · 100% | 6/6 · 100% | 100% |
| [test_access_weak.py](test_access_weak.py) | 2 | 5/5 · 100% | 2/2 · 100% | 100% |
| [test_access_complete.py](test_access_complete.py) | 4 | 5/5 · 100% | 2/2 · 100% | 100% |

The first shipping report showed **71%** in the terminal. With branch measurement enabled, the tool counted 8 executed statements and 4 covered branches out of 17 total opportunities. That gives 12/17, or about 71%. I used the JSON report to read the two percentages separately.

## Shipping cases I missed

The first two tests use weight 10. Standard shipping costs 20 and express costs 30. The missing-line report pointed to lines 3, 8 and 12.

| Missing line | Rule I checked | Inputs and expected results |
| --- | --- | --- |
| 3 | Weight must be positive | 0 and −5 both raise `ValueError` |
| 8 | Add 50 when weight is above 100 | 100 costs 200, 101 costs 252 and 150 costs 350 |
| 12 | Free shipping starts at 1,000 | 999 gives `False`, 1,000 and 1,500 give `True` |

My old assertion expected `False` for 1,500. Running that line still counted toward coverage. I checked the rule `order_total >= 1000`, corrected the expectation and included 999 to exercise the other result.

## Why both access suites reached 100%

```python
if user_role == "admin" and is_active:
    access = "granted"
```

The first suite takes both paths through the `if`. An active admin gets access. An inactive user is denied. Python can stop evaluating `and` as soon as the role check is false, so the second test never needs to evaluate `is_active`.

| Role | Active | Expected | First suite | Expanded suite | Result after changing `and` to `or` |
| --- | --- | --- | --- | --- | --- |
| Admin | Yes | Granted | Tested | Tested | Granted |
| Admin | No | Denied | Missing | Tested | **Granted incorrectly** |
| User | Yes | Denied | Missing | Tested | **Granted incorrectly** |
| User | No | Denied | Tested | Tested | Denied |

### The one-line experiment

I changed `and` to `or` in a temporary copy of [access.py](access.py) and reran the two files separately. The repository uses the original `and` rule.

| Suite | Original rule | Changed rule |
| --- | --- | --- |
| Two access tests | 2 passed | 2 passed |
| Four access tests | 4 passed | 2 passed, 2 failed |

The failures were `test_admin_inactive_denied` and `test_non_admin_active_denied`. Those are the two rows where the conditions disagree. With `or`, either condition alone grants access. This was the clearest reason for me to keep the extra tests.

## How I ran it

From this folder, I used the [coverage settings](.coveragerc) for the full report. They enable branches and set the minimum combined coverage to 80%.

```bash
python3 -m pytest -q --cov --cov-report=term-missing --cov-report=html
```

I opened `htmlcov/index.html` to inspect the lines. For the individual comparisons below, I set the minimum to zero for that run so I could inspect the smaller suite even when it fell below 80%.

```bash
python3 -m pytest -q test_shipping.py --cov=shipping --cov-fail-under=0 --cov-report=term-missing --cov-report=json
python3 -m pytest -q test_shipping_complete.py --cov=shipping --cov-fail-under=0 --cov-report=term-missing --cov-report=json
python3 -m pytest -q test_access_weak.py --cov=access --cov-fail-under=0 --cov-report=term-missing --cov-report=json
python3 -m pytest -q test_access_complete.py --cov=access --cov-fail-under=0 --cov-report=term-missing --cov-report=json
```

Each command replaces `coverage.json`. I checked `covered_lines`, `num_statements`, `covered_branches` and `num_branches` under `totals` after each run.

## What I learned

The shipping report helped me find code I had never exercised. For access control, the report had no missing lines. I needed the four input combinations to see which cases I had left out.
