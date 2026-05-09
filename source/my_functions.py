import pytest


def add(num1, num2):
    return num1 + num2


def sub(num1, num2):
    return num1 - num2


def mult(num1, num2):
    return num1 * num2


def div(num1, num2):
    with pytest.raises(ZeroDivisionError):
        return num1 / num2
    return num1 / num2


def pow(num1, num2):
    return num1 ** num2
