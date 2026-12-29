# Lab 01 – Testing fundamentals

I started with simple tests for numbers, strings and lists. Then I used a calculator to practice setting up inputs, checking the result and reading a failure message.

**My test run — 14 passed** with Python 3.13.1 and pytest 9.1.1.

## What I tested

| File | What I checked | Passed |
| --- | --- | ---: |
| [test_first.py](test_first.py) | Addition, uppercase text and the number of fruits in a list | 3 |
| [test_with_print.py](test_with_print.py) | The same checks with a print statement in the addition test | 3 |
| [test_calculator.py](calculator/test_calculator.py) | Addition, subtraction, multiplication and division | 4 |
| [test_aaa_calculator.py](AAA-pattern-calculator/test_aaa_calculator.py) | Adding two prices and splitting a bill | 2 |
| [test_exceptions.py](failing-test/test_exceptions.py) | Division by zero and the error message | 2 |

## How I used Arrange, Act, Assert

In the price example, I wanted to check the total for a book and a pen. I used `add` from [calculator.py](calculator.py).

```python
def test_add_two_prices():
    # Arrange
    book = 80
    pen = 15

    # Act
    total = add(book, pen)

    # Assert
    assert total == 95
```

I chose the expected total before calling the function. If I used `add(book, pen)` on both sides of the assertion, the same mistake could give me a passing test.

For division, I checked that `divide(5, 2)` returns `2.5`. Passing zero as the divisor changes what I expect. The test passes when the function raises the right exception.

```python
with pytest.raises(ValueError, match="^Cannot divide by zero$"):
    divide(5, 0)
```

The first exception test checks the error type. The second also checks the full message, including where it starts and ends.

## How I ran it

From this folder, I ran the regular tests and then used `-s` to see the printed output.

```bash
python3 -m pytest -q
python3 -m pytest -q -s test_with_print.py
```

The second run printed `Addition result: 2` and all three tests passed. The print statement lets me see the value. The assertion decides whether it is correct.

## Reading a failure

I ran [failure_example.py](failing-test/failure_example.py) separately. Its filename keeps this deliberate mistake outside the regular run.

```bash
python3 -m pytest -q failing-test/failure_example.py
```

```text
E   assert 4 == 5
1 failed
```

The input was 2 and 2. The calculator gave 4, but the test expected 5. I would correct the expected total. This example taught me to check the inputs and the expected answer before changing the function.
