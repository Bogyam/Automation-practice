import pytest

@pytest.fixture
def data():
    return 20

@pytest.mark.parametrize("num",[1,2,3])
def test_sum(data,num):
    result = data + num
    assert result > 20