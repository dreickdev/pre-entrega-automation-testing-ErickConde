import pytest
from pages.login_page import LoginPage
from utils.datos import leer_csv_login


LISTA_USUARIOS = leer_csv_login("login.csv")

@pytest.mark.parametrize("usuario, clave, debe_funcionar", LISTA_USUARIOS)
def test_login_desde_csv(driver, usuario, clave, debe_funcionar):
    
    login_page = LoginPage(driver)
    driver.get("https://www.saucedemo.com/")
    
   
    login_page.login(usuario, clave)
    
  
    if debe_funcionar:
    
        assert "inventory.html" in driver.current_url, f"Falló login con usuario válido: {usuario}"
    else:
       
        assert "inventory.html" not in driver.current_url, f"Usuario bloqueado/malo logró entrar: {usuario}"

@pytest.mark.smoke
def test_login_usuario_valido_smoke(driver):
    """Test rápido solo para verificar que el sistema no está caído"""
    driver.get("https://www.saucedemo.com/")
    LoginPage(driver).login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url
