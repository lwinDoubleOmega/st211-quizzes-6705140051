import pytest


@pytest.mark.xfail(reason="Example of a known failure", strict=True)
def test_known_broken_feature():
    assert 1 == 2  # This test is expected to fail due to a known bug

def test_actually_passes_now():
    assert 1 == 1  # This test will pass
