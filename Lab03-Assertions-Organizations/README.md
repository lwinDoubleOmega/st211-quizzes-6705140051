# Lab 03 – Assertions and test organization

I practiced choosing an assertion for the value I was checking. Then I used the shopping cart to group related tests and run smoke and regression checks separately.

**My test run — 18 passed, 1 skipped and 1 expected failure** with Python 3.13.1 and pytest 9.1.1.

## What ran

| Folder | What I checked | Result |
| --- | --- | --- |
| [assertion-types](assertion-types/) | Lists, dictionaries, sets and floating-point values | 6 passed |
| [shopping-cart](shopping-cart/) | Initial count and total, adding an item and summing prices | 4 passed |
| [markers](markers/) | Two smoke tests, one slow test, one regression test and strict marker checking | 5 passed |
| [skipping-and-expected-failures](skipping-and-expected-failures/) | A future feature, two environment checks and two assertion examples | 3 passed, 1 skipped, 1 xfailed |

## Choosing the assertion

In [test_collection.py](assertion-types/test_collection.py), I used direct equality when the order of the list mattered. For `[3, 1, 2]`, I sorted the result before comparing it with `[1, 2, 3]` because I only wanted to check the contents.

In [test_floats.py](assertion-types/test_floats.py), both of these assertions pass.

```python
assert 0.1 + 0.2 != 0.3
assert 0.1 + 0.2 == approx(0.3)
```

The sum is `0.30000000000000004`. The first assertion shows the small difference. The second uses the tolerance from `pytest.approx`. My earlier test used `!= approx(0.3)`, which asked for a difference larger than the tolerance.

## Smoke and regression tests

My smoke tests check that a new cart is empty and a book priced at 100 gives a total of 100. My [regression example](markers/test_markers.py) checks what happens when the same item appears twice.

```python
@pytest.mark.regression
def test_cart_total_keeps_both_items_with_same_name():
    cart = ShoppingCart()
    cart.add_item("Pen", 5)
    cart.add_item("Pen", 5)
    assert cart.total() == 10
```

A cart that accidentally replaces the first pen with the second would return 5. The single-book smoke test would still pass.

## How I ran it

From this folder, I used the markers registered in [pytest.ini](../pytest.ini).

```bash
python3 -m pytest -q -ra
python3 -m pytest -q -m smoke
python3 -m pytest -q -m regression
python3 -m pytest -q -m "not slow"
```

The smoke run gave **2 passed, 18 deselected**. The regression run gave **1 passed, 19 deselected**. Deselected tests were outside the filter.

## Reading the other results

- **SKIPPED** — `test_future_feature` has an unconditional skip. The Python version and hosts-file checks ran on my machine. They can skip on another machine.
- **XFAIL** — `test_known_broken_feature` runs the deliberately wrong check `1 == 2`. I added the missing `@` so pytest applies the decorator. With `strict=True`, an unexpected pass needs attention.
- **Collection error** — I originally had a spelling mismatch between `ShoppingCsrt` and `ShoppingCart`. Fixing the class name let pytest import the tests. The [strict marker exercise](markers/README.md) checks a different collection error in a separate process.

I now check whether pytest collected a test before I start debugging the assertion inside it.
