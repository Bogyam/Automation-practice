import pytest

def divide(a,b):
    return a/b

@pytest.mark.parametrize("a,b,result",[(10,2,5),
                                       (9,3,3)])
def test_divide(a,b,result):
    assert divide(a,b) == result
