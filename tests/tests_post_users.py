import requests

BASE_URL = "https://reqres.in/api"

def test_create_user():
    payload = {
        "name": "Susan",
        "job": "QA"
    }

    response = requests.post(f"{BASE_URL}/users", json=payload)

    assert response.status_code == 201

    data = response.json()
    assert "id" in data
    assert "createdAt" in data

    import requests

BASE_URL = "https://reqres.in/api"

def test_create_user():
    payload = generate_user()

    response = requests.post(f"{BASE_URL}/users", json=payload)

    assert response.status_code == 201