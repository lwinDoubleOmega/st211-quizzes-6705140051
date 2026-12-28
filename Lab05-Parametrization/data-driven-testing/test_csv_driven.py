from pathlib import Path
import csv
import pytest
from validate import is_valid_login

def load_login_cases():
    cases = []
    with Path(__file__).with_name("logins.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            expected = row["valid"] == "True" # convert string to boolean
            cases.append((row["username"], row["password"], expected))
    return cases

@pytest.mark.parametrize("username,password,expected", load_login_cases())
def test_login_validation(username, password, expected):
    assert is_valid_login(username, password) == expected
