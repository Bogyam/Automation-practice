import pytest

@pytest.fixture
def first():
    print("first setup")
    yield
    print("first teardown")
@pytest.fixture
def second():
    print("second setup")
    yield
    print("second teardown")

def test_order(first, second):
    print("order setup")