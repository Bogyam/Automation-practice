import pytest
import requests

@pytest.mark.parametrize("user_id,expected_status",[(1,200),(2,200),(23,404)])
def test_create_user(user_id,expected_status):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url)
    assert response.status_code == expected_status


