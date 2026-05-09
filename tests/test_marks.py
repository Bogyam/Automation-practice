import pytest

@pytest.mark.smoke
def test_login():
    assert True

@pytest.mark.regression
def test_payment():
    assert True

@pytest.mark.skip(reason="API not ready")
def test_profile():
    assert True

@pytest.mark.xfail(reason="Known bug")
def test_cart():
    assert 1 == 2