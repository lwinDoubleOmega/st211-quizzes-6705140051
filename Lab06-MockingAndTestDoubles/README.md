# Lab 06 – Mocking and test doubles

I wanted to test weather, payments and email without depending on a random temperature or a live service. I used `Mock` to supply a dependency and `patch` to replace a function where my code looks it up.

**My test run — 36 passed** with Python 3.13.1 and pytest 9.1.1.

## What I tested

| Folder | What I checked | Passed |
| --- | --- | ---: |
| [randomness](randomness/) | One random result and four temperatures I chose | 5 |
| [mock-objects](mock-objects/) | Attributes, fixed values, exceptions, sequences, functions, payments and a user lookup | 15 |
| [patching-dependencies](patching-dependencies/) | A report name, a welcome email and two weather results | 4 |
| [verifying-calls](verifying-calls/) | Call arguments, counts, rejected payments and retries | 12 |

## Making the weather test repeatable

The [first test](randomness/test_problem.py) accepts any of four weather descriptions. A function that always returns `"Hot"` could pass that check. In [the patched tests](randomness/test_solution_preview.py), I control the temperature and check the exact description.

```python
def test_freezing_weather():
    with patch('random_weather.get_temperature', return_value=-5):
        assert describe_weather() == "Freezing"
```

| Temperature | −5 | 10 | 20 | 30 |
| --- | --- | --- | --- | --- |
| Expected result | Freezing | Cold | Warm | Hot |

The separate [decorator exercise](patching-dependencies/test_weather.py) uses a different weather module. It gives `"Pleasant"` at 20. I check the module name first when two examples use the same function name.

## What each mock returns

| Setup | What I observed |
| --- | --- |
| [Fixed list](mock-objects/test_side_effect_list.py) with `return_value` | Both calls returned the whole list `[1, 2]`. |
| [Sequence](mock-objects/test_side_effect_list.py) with `side_effect` | The first three calls returned A, B and C. The fourth raised `StopIteration`. |
| [Function](mock-objects/test_side_effect_function.py) with `side_effect` | `triple` returned 15 for 5 and 6 for 2. |
| [Exception](mock-objects/test_side_effect_exception.py) with `side_effect` | Calling `login()` raised `ValueError` with the message `Invalid credentials`. |

I originally set the login exception without calling the mock. That test could pass without checking anything. I moved the call inside `pytest.raises` so a missing exception would fail the test.

## Checking the payment attempts

In [test_retry.py](verifying-calls/test_retry.py), I gave the gateway two connection errors followed by a successful response.

```python
gateway = Mock()
gateway.charge.side_effect = [ConnectionError(), ConnectionError(), "OK"]
assert charge_with_retry(gateway, 150) == "OK"
assert gateway.charge.call_args_list == [call(150), call(150), call(150)]
```

```mermaid
flowchart LR
    A["Charge 150"] --> B["Connection error"]
    B --> C["Retry 150"] --> D["Connection error"]
    D --> E["Retry 150"] --> F["OK · stop"]
```

All four retry tests passed. I also checked that a first-attempt success stops after one call, a limit of two stops after two failures, and zero allowed attempts raises `ValueError` before any charge.

The earlier [payment service](mock-objects/payment_service.py) calls `change`. The [call verification exercise](verifying-calls/test_verify_payment.py) uses `charge`. For zero or negative amounts, I checked both the error and `assert_not_called()`.

## How I ran it

From this folder I ran the suite, then selected the side effects and the retry cases.

```bash
python3 -m pytest -q
python3 -m pytest -q mock-objects -k side_effect
python3 -m pytest -q verifying-calls/test_retry.py
```

My [email test](patching-dependencies/test_notifications.py) checks the returned message and verifies that the sender received the correct address and subject exactly once. A function could return the right text even if it skipped the email. That is where checking the call helped me.
