import requests
import json
import pytest


def test_users_page():

    params = {
        "page": 2
    }

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        params=params
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0
    for user in data:
        assert "id" in user
        assert "name" in user
        assert "email" in user
