# Lab 05 – Parameterization

I started with even and odd numbers, then used the same idea for discounts, login data and browser fixtures. My main question was how many tests pytest would run when I gave one function several inputs.

**My test run — 57 passed and 1 expected failure** with Python 3.13.1 and pytest 9.1.1.

## Where the 58 cases came from

| Folder | How I counted the cases | Result |
| --- | --- | --- |
| [basic-parameterization](basic-parameterization/) | 5 even numbers, 5 odd numbers and 6 factorials | 16 passed |
| [multiple-parameters](multiple-parameters/) | 5 valid discounts, 4 invalid percentages and 6 pairs of numbers | 15 passed |
| [parameter-ids](parameter-ids/) | 4 user examples, 3 named discounts and 3 squares | 9 passed, 1 xfailed |
| [parametrized-fixtures](parametrized-fixtures/) | 2 tests for each of 3 browser names, plus 3 database names | 9 passed |
| [data-driven-testing](data-driven-testing/) | 4 CSV login rows and 4 JSON examples | 8 passed |

## A row of values or every combination?

In the [discount tests](multiple-parameters/test_discount.py), the price, percentage and expected result belong together. The row `(200, 25, 150)` means a 25% discount on 200 should leave 150. Each row gives me one test.

In [test_multi.py](multiple-parameters/test_multi.py), I wanted every combination, so I stacked the decorators.

```python
@pytest.mark.parametrize("x", [1, 2, 3])
@pytest.mark.parametrize("y", [10, 20])
def test_combinations(x, y):
    assert x + y > 0
```

| y and x | x = 1 | x = 2 | x = 3 |
| --- | --- | --- | --- |
| y = 10 | `[10-1]` | `[10-2]` | `[10-3]` |
| y = 20 | `[20-1]` | `[20-2]` | `[20-3]` |

I counted six cases in the collection output. The IDs start with y because pytest applies the bottom decorator first.

## Reading a failure by its ID

The default labels for the user dictionaries were `user0` and `user1`. With [custom IDs](parameter-ids/test_custom_ids.py), I saw `alice_age_30` and `bob_age_25`. I can tell which input to check directly from the test name.

In [test_param_marks.py](parameter-ids/test_param_marks.py), I marked only the `known_bug` row as an expected failure. The example expects 20 for 5 squared. The calculation gives 25. The rows for 2 and 3 both passed.

## Working with data files and fixtures

- The [CSV loader](data-driven-testing/test_csv_driven.py) reads the expected value as text. I compare it with `"True"` because even `bool("False")` gives `True`. This exercise checks whether both login fields have a value.
- The [JSON loader](data-driven-testing/test_data_driven.py) reads pairs such as `123abc` and `123ABC`. Both loaders use `Path(__file__).with_name(...)` so they work when I run pytest from the repository root.
- The [browser fixture](parametrized-fixtures/test_browsers.py) passes a name to each test and prints setup and teardown messages. The exercise simulates the browser lifecycle using strings.

## How I ran it

From this folder, I used `--collect-only` to see the IDs before running the cases.

```bash
python3 -m pytest -q -ra
python3 -m pytest -q --collect-only parameter-ids multiple-parameters/test_multi.py
python3 -m pytest -q -s multiple-parameters/test_multi.py
python3 -m pytest -q -s parametrized-fixtures
```

I use rows when the expected result belongs to a specific input. I stack parameters when every pairing makes sense. That distinction helped me avoid creating extra cases with the wrong expected answer.
