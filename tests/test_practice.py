import pytest

@pytest.fixture
def data():
    return []

def test_one(data):
    data.append(1)
    assert data == [1]

def test_two(data):
    data.append(2)
    assert data == [2]