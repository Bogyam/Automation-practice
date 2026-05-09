import requests
import pytest

@pytest.mark.parametrize("user_id",[1,2,3])
def test_create_user(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200