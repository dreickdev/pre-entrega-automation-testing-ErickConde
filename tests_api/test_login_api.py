import pytest
import requests

BASE_URL = "https://dummyjson.com" # (el otro llink daba error "BASE_URL = "https://reqres.in/api"" )

@pytest.mark.api
@pytest.mark.parametrize("username, password, status_esperado", [
    ("emilys", "emilyspass", 200),
    ("emilys", "wrongpass", 400)
])
def test_login_api(username, password, status_esperado):
    url = f"{BASE_URL}/auth/login"
    payload = {"username": username, "password": password}
    
    response = requests.post(url, json=payload)
    
    assert response.status_code == status_esperado
    
    if status_esperado == 200:
        assert "accessToken" in response.json()
    elif status_esperado == 400:
        assert "message" in response.json()