import pytest

@pytest.fixture
def multiplier():
    return 4

@pytest.mark.parametrize("number,Expected",[(1,5),(2,10),(2,15)])
def test_multiplier(multiplier, number, Expected):
    assert multiplier * number == Expected


@pytest.fixture
def data():
    return ["sai","sai","sai","sai"]

def test_data(data):
    assert data == ["sai","sai","sai","sai"]

def test_list_lenght(data):
    assert len(data) == 3