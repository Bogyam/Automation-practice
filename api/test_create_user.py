import requests

def test_create_user():
    url = "https://jsonplaceholder.typicode.com/posts"

    payload = {
        "name":"praveen" ,
        "role": "engineering"

    }
    response = requests.request("POST", url, json=payload)
    data = response.json()
    print(data)
    assert response.status_code == 201
    assert data["name"] == "praveen"
    assert data["role"] == "engineering"