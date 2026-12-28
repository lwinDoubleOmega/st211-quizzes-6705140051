import re


class convertfromRoman:
    def __init__(self, roman):
        self.roman = roman
        self.roman_numerals = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

    def convert(self):
        if not isinstance(self.roman, str) or not self.roman:
            raise ValueError("Enter a Roman numeral")

        roman = self.roman.upper()
        # Check the thousands, hundreds, tens and ones before adding them up.
        pattern = r"M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})"
        if not self.roman.isascii() or not re.fullmatch(pattern, roman):
            raise ValueError("Invalid Roman numeral")

        total = 0
        prev_value = 0

        for char in reversed(roman):
            value = self.roman_numerals[char]
            if value < prev_value:
                total -= value
            else:
                total += value
            prev_value = value

        return total
