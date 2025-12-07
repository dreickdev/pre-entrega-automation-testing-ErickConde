import pytest
import requests

@pytest.mark.api
def test_get_users_structure():
    url = "https://dummyjson.com/users"
    response = requests.get(url)
    
    assert response.status_code == 200
    
    users_list = response.json()['users']
    assert len(users_list) > 0
    
    for user in users_list:
        assert "id" in user
        assert "firstName" in user
        assert "lastName" in user
        assert "email" in user
        assert "image" in user
        assert "http" in user['image']