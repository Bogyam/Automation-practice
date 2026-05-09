import requests

def test_get_users():

    url = "https://gorest.co.in/public/v2/users"

    response = requests.get(url)

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200