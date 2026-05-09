import requests

def test_get_users():
    url = "https://jsonplaceholder.typicode.com/posts/2"
    response = requests.get(url)
    data = response.json()
    print(data)
    assert response.status_code == 200