import pytest

import source.my_functions as my_functions


def test_add():
    result = my_functions.add(1, 2)
    assert result == 3


def test_sub():
   result = my_functions.sub(1, 2)
   assert result == 1

def test_div():
    with pytest.raises(ZeroDivisionError):
        my_functions.div(13 , 0)

def test_add_string():
    result = my_functions.add("i like ", "chiti")
    assert result == "i like chiti"


