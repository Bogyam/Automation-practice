import requests

def test_single_user():
    response = requests.get("https://reqres.in/api/users/2")
    data = response.json()
    print(data)
    assert response.status_code == 200