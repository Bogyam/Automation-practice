import pytest
from source.calculatorr import add

@pytest.fixture
def numbers():
    return(5,3)

def test_add(numbers):
    a,b = numbers
    assert add(a,b) == 8