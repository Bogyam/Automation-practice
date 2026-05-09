import pytest
import requests

def test_api_get():
    url = "https://jsonplaceholder.typicode.com/users/2"
    response = requests.get(url)
    data = response.json()
    print(data)
    assert response.status_code == 200
    assert data["id"] == 2
    assert data["name"] == "Ervin Howell"
    assert data["email"] == "Shanna@melissa.tv"
    assert data["address"]["city"] == "Wisokyburgh"
