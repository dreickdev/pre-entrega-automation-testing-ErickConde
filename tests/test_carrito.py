import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_agregar_al_carrito(driver):
    driver.get("https://www.saucedemo.com")
    
    LoginPage(driver).login("standard_user", "secret_sauce")
    
    inventory = InventoryPage(driver)
    inventory.add_first_item_to_cart()
    
    cart = CartPage(driver)
    assert cart.get_badge_number() == "1"
    
    inventory.go_to_cart()
    assert cart.get_cart_items_count() == 1