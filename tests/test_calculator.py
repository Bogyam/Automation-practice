import pytest
from source.calculator import calculator


class Testcalculator:

    def setup_method(self):
        print("\nSetup method running")
        self.calc = calculator()

    def teardown_method(self):
        print("\nTeardown method running")

    def test_add(self):
        assert self.calc.add(5, 5) == 10

    def test_sub(self):
        assert self.calc.sub(10, 3) == 7
