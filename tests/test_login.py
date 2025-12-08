import pytest
from pages.login_page import LoginPage
from utils.logger import get_logger

log = get_logger()

@pytest.mark.smoke
def test_login_exitoso(driver):
    log.info("Inicio del Test: Login Exitoso")
    
    driver.get("https://www.saucedemo.com")
    log.info("Navegando a SauceDemo")
    
    login_page = LoginPage(driver)
    
    log.info("Ingresando credenciales válidas...")
    login_page.login("standard_user", "secret_sauce")
    
    log.info("Verificando redirección...")
    assert "inventory.html" in driver.current_url
    
    log.info("¡Test Finalizado con Éxito!")