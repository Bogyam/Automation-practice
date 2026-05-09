import pytest
@pytest.fixture(params=[1,2,3,4])
def numbers(request):
    return request.param

def test_numbers(numbers):
    if numbers == 2:
        pytest.fail("Should fail")
    assert numbers
