import pytest

@pytest.fixture(scope="module")
def database():
    print("connecting to database")
    db = {"users":[]}
    yield db
    print("disconnecting from database")

def test_database(database):
    database["users"].append("sai")
    database["users"].append("sai2")
    assert True

def test_user_count(database):
    assert len(database["users"]) == 2

