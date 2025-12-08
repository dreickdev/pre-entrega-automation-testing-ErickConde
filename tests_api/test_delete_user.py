import pytest
import requests

BASE_URL = "https://dummyjson.com"

@pytest.mark.api
def test_delete_user():
    url = f"{BASE_URL}/users/1"
    
    response = requests.delete(url)
    
    assert response.status_code == 200
    data = response.json()
    
    # Validaciones específicas de eliminación
    assert data['isDeleted'] is True
    assert "deletedOn" in data
    assert response.elapsed.total_seconds() < 1.5
    