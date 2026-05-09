import pytest

@pytest.mark.parametrize("nums", [1, 2, 3, 4, 5, 6, 7, 8, 9])
def test_even(nums):
    assert nums % 2 == 0
    assert True
