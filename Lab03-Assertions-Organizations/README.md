# Lab 03 – Assertions and test organization

I used [collection and float assertions](assertion-types/) to compare lists, sets, dictionaries and decimal calculations. For example, `0.1 + 0.2` is close enough to 0.3 for `pytest.approx`, even though exact equality fails.

The [shopping cart](shopping-cart/) tests are grouped in a class. The [marker exercises](markers/) use the same cart to check new orders, larger orders and a regression case where two items have the same name.

## Running the tests

From this folder I can run the whole lab or select tests by purpose.

```bash
python3 -m pytest -v -ra
python3 -m pytest -m smoke
python3 -m pytest -m regression
python3 -m pytest -m "not slow"
```

In [skips and expected failures](skipping-and-expected-failures/), `skip` leaves out a future feature and `skipif` checks the environment first. The known-failure example runs and reports XFAIL. A passing example shows what to keep once the problem is fixed.
