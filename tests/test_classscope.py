import pytest

@pytest.fixture(scope="class")
def setup():
    print("setup")
    return "data"

class TestClass:

    def test_data(self,setup):
        print(setup)

    def test_data2(self,setup):
        print(setup)