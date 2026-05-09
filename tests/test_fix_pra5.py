import pytest

@pytest.mark.parametrize("name",["sai","praveen","naidu"])
def test_name(name):
    assert isinstance(name,str)