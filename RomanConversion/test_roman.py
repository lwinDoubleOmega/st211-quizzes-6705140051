import pytest
from romanNumeral import convertfromRoman

def test_convert_mcmxciv():
    converter = convertfromRoman("MCMXCIV")
    assert converter.convert() == 1994


def test_convert_xiv():
    converter = convertfromRoman("XIV")
    assert converter.convert() == 14


def test_convert_iv():
    converter = convertfromRoman("IV")
    assert converter.convert() == 4


@pytest.mark.parametrize("roman, expected", [
    ("I", 1), ("VI", 6), ("IX", 9), ("XVI", 16), ("XL", 40),
    ("XC", 90), ("CD", 400), ("CM", 900), ("MD", 1500),
    ("MMMCMXCIX", 3999), ("mmxxvi", 2026), ("Xiv", 14)
])
def test_convert_valid_roman(roman, expected):
    assert convertfromRoman(roman).convert() == expected


@pytest.mark.parametrize("roman", [
    "", " ", "IIII", "XXXX", "CCCC", "MMMM", "VV", "LL", "DD",
    "ABC", "IIV", "IIX", "VX", "XDD", "CMCC", "MCMC", "MMMMCMXCIX",
    "IC", "IL", "XM", "IXIX", "IV ", None, 10
])
def test_invalid_roman_raises_error(roman):
    with pytest.raises(ValueError):
        convertfromRoman(roman).convert()
