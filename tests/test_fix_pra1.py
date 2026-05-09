import pytest

@pytest.fixture
def base():
    return 10
@pytest.mark.parametrize("value",[1,2,3,4,5])
def test_fix_pra1(base, value):
    result = base + value
    assert result > 10
    assert result < 20

