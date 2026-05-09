import pytest

@pytest.fixture
def base():
    return 10

@pytest.fixture
def multiple(base):
    return base * 2
@pytest.fixture
def divider(multiple):
    return multiple* 2


def test_multiply(divider):
    assert divider == 40