# Data-driven tests

I put the inputs and expected results in separate files so I can add a case without changing the test function.

- `test_data_driven.py` reads `test_cases.json` and compares each uppercase result with the expected text.
- `test_csv_driven.py` reads `logins.csv` and converts the expected value from text to a Boolean. In this exercise both fields must have a value.

Each test finds its data file relative to its own location. Run `python3 -m pytest -v` in this folder to see the individual rows.
