import pytest

@pytest.fixture(scope="module")
def data():
    print("data")
    return ["phone","tablet"]

def test_data(data):
    print(data)

def test_data2(data):
    print(data)