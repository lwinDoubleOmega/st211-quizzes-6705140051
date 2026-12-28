# Roman numeral conversion

I kept my converter's right-to-left calculation. For IV, I add 5 first and subtract 1 because I comes before V. For XIV, the remaining X adds 10, giving 14.

Before converting, I check the order and repetition of the symbols. The converter accepts standard Roman numerals from I to MMMCMXCIX, including lowercase and mixed case. Empty input, invalid characters and invalid forms such as IIII, VX and IIV raise `ValueError`.

Run `python3 -m pytest -v` from this folder. My original IV, XIV and MCMXCIV tests run alongside the parameterized valid and invalid cases.
