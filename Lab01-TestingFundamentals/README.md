# Lab 01 – Testing fundamentals

I started with addition, strings and lists in `test_first.py`. In `test_with_print.py` I printed the result so I could see what pytest captures.

## What I practiced

- [Calculator](calculator/) checks addition, subtraction, multiplication and division, including a negative answer and a decimal answer.
- [Arrange, Act, Assert](AAA-pattern-calculator/) uses two prices. I set up the prices, add them and check the total.
- [Reading failures](failing-test/) checks the exception type and message when the divisor is zero.

Run these commands from this folder.

```bash
python3 -m pytest -v
python3 -m pytest -s test_with_print.py
```

For the failure exercise, run `python3 -m pytest failing-test/failure_example.py` separately. The example expects 5 for 2 + 2. The failure shows the actual result of 4. The regular calculator tests use the correct expectation.
