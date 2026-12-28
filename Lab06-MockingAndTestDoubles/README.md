# Lab 06 – Mocking and test doubles

I used mocks to control what a dependency returns and to check how my code calls it.

| Exercise | What I checked |
| --- | --- |
| [Random weather](randomness/) | A random temperature gives one result per run. Patching the temperature lets me check Freezing, Cold, Warm and Hot every time. |
| [Mock objects](mock-objects/) | I tried fixed return values, exceptions, a sequence, a function, and fake payment and database services. |
| [Patching dependencies](patching-dependencies/) | I replaced the email sender, temperature and year where each function is used. |
| [Verifying calls](verifying-calls/) | I checked arguments and call counts, rejected an invalid payment before charging, and simulated two connection errors before a successful retry. |

## Return values and side effects

If I set `mock.get_data.return_value = [1, 2]`, each call returns the whole list. If I set `side_effect` to a list, each call takes the next item. The next call after the last item raises `StopIteration`. A function as a side effect can calculate a new answer from each input.

## Running the tests

```bash
python3 -m pytest -v
python3 -m pytest mock-objects -k side_effect
python3 -m pytest verifying-calls -v
```

The original payment exercises use two different method names. The first example in `mock-objects/payment_service.py` calls `change`. The call verification example in `verifying-calls/payment.py` uses `charge`. Each has its own tests.
