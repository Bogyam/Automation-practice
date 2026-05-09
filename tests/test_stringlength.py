import pytest

@pytest.mark.parametrize("text",["sa","praveen","naidu","hii"])
def test_length(text):
    assert len(text) > 3