import pytest
import requests

def test_api_post():

    payload = {
        "name": "praveen",
        "email": "nani@123.com",
        "job": "python"
    }
    response = requests.post("https://jsonplaceholder.typicode.com/users", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert response.json()["name"] == payload["name"]
    assert response.json()["email"] == payload["email"]
    user_id = data["id"]

    updatedpayload = {
        "name": "praveen naidu",
        "email": "nani@1123333.com",
        "job": "python developer"
    }
    response = requests.put(f"https://jsonplaceholder.typicode.com/users/{user_id}",json=updatedpayload)
    assert response.status_code in [200,500,404]
    data = response.json()
    assert data["name"] == payload["name"]
    assert data["email"] == payload["email"]
    assert data["job"] == payload["job"]

    response = requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
    assert response.status_code in [200, 500]
    print(response.json())

