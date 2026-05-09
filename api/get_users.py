import requests

response = requests.post("https://fakerestapi.azurewebsites.net/api/v1/Activities")
print(response.json())
print(response.status_code)