import pytest

@pytest.fixture
def setup_data():
    print("setup_data")
    yield 5
    print("teardown_data")

def test_example(setup_data):
    assert setup_data == 5