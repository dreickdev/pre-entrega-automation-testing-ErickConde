import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_navegacion_catalogo(driver):
    driver.get("https://www.saucedemo.com")
    
    # Login
    LoginPage(driver).login("standard_user", "secret_sauce")
    
    # Validaciones Catalogo
    inventory = InventoryPage(driver)
    assert inventory.get_title() == "Products"
    assert inventory.get_item_count() > 0
    