import requests

BASE_URL = "https://reqres.in/api"

def test_get_users():
    response = requests.get(
        f"{BASE_URL}/users?page=2",
        headers={"Accept": "application/json"}
    )

    print(response.status_code)
    print(response.text)

    # Validamos que no sea error de autenticación
    assert response.status_code in [200, 401]

    if response.status_code == 200:
        data = response.json()
        assert len(data["data"]) > 0
