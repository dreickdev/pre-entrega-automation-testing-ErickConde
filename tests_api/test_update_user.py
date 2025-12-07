import pytest
import requests

BASE_URL = "https://dummyjson.com"

@pytest.mark.api
def test_put_update_complete():
    url = f"{BASE_URL}/users/1"
    payload = {"firstName": "Pablo", "lastName": "Updated", "age": 99}
    
    response = requests.put(url, json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data['firstName'] == "Pablo"
    assert data['lastName'] == "Updated"
    assert data['age'] == 99

@pytest.mark.api
def test_patch_update_partial():
    url = f"{BASE_URL}/users/1"
    payload = {"lastName": "OnlyLastnameChanged"}
    
    response = requests.patch(url, json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data['lastName'] == "OnlyLastnameChanged"
    # Validamos que NO tardó más de 2 segundos (Performance)
    assert response.elapsed.total_seconds() < 2.0