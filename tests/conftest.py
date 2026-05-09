import pytest

@pytest.fixture(scope="session")
def data():
    print("connecting to database")
    return []

