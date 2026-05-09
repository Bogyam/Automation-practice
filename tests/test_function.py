import pytest

@pytest.fixture(scope="function")
def data():
    print("setting up function scope")
    return []

def test_one(data):
    data.append(1)
    print(data)
    assert data == [1]
def test_two(data):
    print(data)
    assert data == []