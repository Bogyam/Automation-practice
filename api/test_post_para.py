import pytest
import requests

@pytest.mark.parametrize("name,job",[
    ("sai","qa"),("chiti","kukkapilla"),("haa","alagadam")
])
def test_create_user(name,job):
    payload = {"name":name,"job":job}
    response = requests.put("https://jsonplaceholder.typicode.com/posts",json=payload)
    assert response.status_code == 404
    assert response.json()["name"] == payload["name"]
    assert response.json()["job"] == payload["job"]
