import pytest

@pytest.fixture
def cart():
    return ["phone","tablet","laptop"]

@pytest.mark.parametrize("item",["phone","tablet","wallet"])
def test_item(item,cart):
    assert item in cart