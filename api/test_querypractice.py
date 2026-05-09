import requests
import json
import pytest

def test_query_practice():
    params = {
        "page": 1
    }
    response = requests.get("https://jsonplaceholder.typicode.com/users", params=params)
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    data = response.json()
    assert data["page"] == 1

