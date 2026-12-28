# Lab 07 – Code coverage

I compared the smaller test sets with the complete ones for shipping costs and user access.

- `test_shipping.py` checks basic and express delivery. `test_shipping_complete.py` adds zero and negative weights, the heavy-item surcharge and the free-shipping rule. Orders of 999 are below the threshold. Orders of 1,000 and 1,500 qualify.
- `test_access_weak.py` checks an active admin and an inactive user. The complete version also tries an inactive admin and an active user. These cases make it easier to catch a change from `and` to `or`.

## Running the tests

From this folder, compare the two sets.

```bash
python3 -m pytest test_shipping.py test_access_weak.py -v
python3 -m pytest test_shipping_complete.py test_access_complete.py -v
python3 -m pytest --cov --cov-report=term-missing --cov-report=html
```

The [coverage settings](.coveragerc) measure branches for `shipping` and `access` and set a minimum of 80%. Open `htmlcov/index.html` to inspect the report.

The old test for 1,500 ran the right line but expected the wrong result. Coverage helped me find untested paths. Checking the rule helped me fix the assertion.
