# Roman numeral conversion

I started with three examples, IV, XIV and MCMXCIV. Then I added tests for lowercase letters, the smallest and largest supported values, and inputs that look like Roman numerals but break the rules.

**My test run — 39 passed** with Python 3.13.1 and pytest 9.1.1.

## Files and test results

[romanNumeral.py](romanNumeral.py) contains my `convertfromRoman` class. [test_roman.py](test_roman.py) contains the original examples and two parameterized tests.

| Group | Examples | Passed |
| --- | --- | ---: |
| Original cases | IV = 4, XIV = 14, MCMXCIV = 1994 | 3 |
| Valid parameterized cases | I, IX, XL, CM, MMMCMXCIX, mmxxvi and Xiv | 12 |
| Invalid parameterized cases | Empty input, repetition, wrong order, invalid characters and incorrect types | 24 |

## How I calculated XIV

I read the symbols from right to left. When the current symbol is smaller than the one I just read, I subtract its value. Otherwise I add it.

```python
for char in reversed(roman):
    value = self.roman_numerals[char]
    if value < prev_value:
        total -= value
    else:
        total += value
    prev_value = value
```

| Symbol read | Value | Previous value | Calculation | Running total |
| --- | ---: | ---: | --- | ---: |
| V | 5 | 0 | 0 + 5 | 5 |
| I | 1 | 5 | 5 − 1 | 4 |
| X | 10 | 1 | 4 + 10 | 14 |

The second step is the one I pay attention to. Adding all three values would give 16. Subtracting I before V gives the correct total of 14.

## Why I validate first

The calculation can produce a number for an invalid input. For example, reading `IL` backwards would give 49, but the standard form is `XLIX`. I check the format before entering the loop.

```mermaid
flowchart TD
    A["Input"] --> B{"Nonempty string?"}
    B -->|No| E["Raise ValueError"]
    B -->|Yes| C["Convert to uppercase"]
    C --> D{"ASCII and valid Roman groups?"}
    D -->|No| E
    D -->|Yes| F["Read from right to left"]
    F --> G["Return the total"]
```

The pattern checks the thousands, hundreds, tens and ones in order. Each group can be empty, so I check the empty string separately. The converter accepts lowercase and mixed case. It rejects extra spaces.

| Input | Result | What I checked |
| --- | --- | --- |
| `I` and `MMMCMXCIX` | 1 and 3999 | Both ends of the supported range |
| `mmxxvi` and `Xiv` | 2026 and 14 | Uppercase conversion |
| `IIII`, `VV`, `MMMM` | `ValueError` | Invalid repetition |
| `IIV`, `VX`, `IL`, `IXIX` | `ValueError` | Invalid order or subtraction |
| `"IV "`, `"ABC"`, `""` | `ValueError` | Whitespace, unexpected characters and empty text |
| `None`, `10` | `ValueError` | Inputs of the wrong type |

## How I ran it

From this folder, I ran the whole suite and then checked each parameterized group separately.

```bash
python3 -m pytest -q
python3 -m pytest -q -k convert_valid_roman
python3 -m pytest -q -k invalid
```

The two filtered runs gave 12 and 24 passes. The other three are my original tests. Renaming `testRoman.py` to `test_roman.py` let pytest discover those tests automatically.

## One extra check

I also generated the standard Roman form of each number from 1 through 3,999 in a separate check. I built each numeral by taking the largest matching value first, including pairs such as CM and IV. All 3,999 converted back to the starting number. I kept that count separate from the 39 pytest cases.

That check gave me confidence in the valid range. I still needed the invalid cases to check what the converter rejects.
