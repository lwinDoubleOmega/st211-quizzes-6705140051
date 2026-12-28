import pytest


@pytest.fixture(scope="session")
def sample_rates():
    print("Load example rates once for this test session")
    return {"USD": 35, "THB": 1}


def test_convert_dollars_to_baht(sample_rates):
    assert 2 * sample_rates["USD"] == 70


def test_baht_stays_same(sample_rates):
    assert 100 * sample_rates["THB"] == 100
