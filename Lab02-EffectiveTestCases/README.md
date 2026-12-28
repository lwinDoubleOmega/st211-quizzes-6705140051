# Lab 02 – Effective test cases

I used the same bank account in several exercises so I could compare how the tests were written.

| Exercise | What I checked |
| --- | --- |
| [Bad example](bad-test/) | Three actions and one final balance make a failure harder to locate. |
| [Clear AAA test](clear-AAA-test/) | One deposit changes the balance from 100 to 150. |
| [Test independence](test-independence/) | A withdrawal from a fresh account gives the same result every time. |
| [Descriptive names](descriptive-test-names/) | I checked invalid deposits, overdrafts and withdrawing the exact balance. |
| [Boundaries](boundary-values/) | I checked both sides of 60, 70 and 80, plus the ends of the valid range from 0 to 100. |
| [Positive and negative tests](positive-negative-testing/) | I tried valid emails and ages, invalid email formats, negative ages and the wrong data type. |

Run `python3 -m pytest -v` from this folder.

## Why order matters

My original shared-account exercise is in `test-independence/dependent_example.py`. Run it once with both tests, then with the withdrawal alone.

```bash
python3 -m pytest test-independence/dependent_example.py
python3 -m pytest test-independence/dependent_example.py::test_withdraw
```

The second command deliberately fails. The test expects 120 because it assumes a deposit already happened. Starting with 100 and withdrawing 30 gives 70. In the normal suite I keep the two steps in one scenario and give each independent test its own account.
