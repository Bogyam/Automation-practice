import pytest

def is_postive(nums):
    return nums >= 0

@pytest.mark.parametrize("num,expected", [(5,True),(4,False),(3,True),(2,False),
                                          (-1,False),
                                          (0,False),
                                          (10,True),(9,False)])
def test_positive(num,expected):
    assert expected == is_postive(num)