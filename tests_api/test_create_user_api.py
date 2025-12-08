import pytest
import requests

@pytest.mark.api
@pytest.mark.parametrize("nombre, apellido, edad", [
    ("Matias", "Tester", 25),
    ("Pablo", "Developer", 30),
    ("Silvia", "Product Owner", 40)
])
def test_create_user(nombre, apellido, edad):
    url = "https://dummyjson.com/users/add"
    payload = {"firstName": nombre, "lastName": apellido, "age": edad}
    
    response = requests.post(url, json=payload)
    
    assert response.status_code in [200, 201]
    
    data = response.json()
    assert data['firstName'] == nombre
    assert data['lastName'] == apellido
    assert data['age'] == edad
    assert "id" in data