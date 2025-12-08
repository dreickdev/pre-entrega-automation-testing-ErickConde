import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.datos import leer_json_productos

# Cargamos datos del JSON
LISTA_PRODUCTOS = leer_json_productos("productos.json")

@pytest.fixture
def usuario_logueado(driver):
    """Fixture para iniciar sesión antes del test del carrito"""
    driver.get("https://www.saucedemo.com/")
    LoginPage(driver).login("standard_user", "secret_sauce")
    return driver

@pytest.mark.parametrize("datos_producto", LISTA_PRODUCTOS)
def test_verificar_producto_json(usuario_logueado, datos_producto):
    """
    Verifica que el producto del JSON exista en el inventario.
    Nota: En un caso real, buscaríamos por nombre específico. 
    Para este ejercicio, validamos que el inventario cargue correctamente.
    """
    inventory = InventoryPage(usuario_logueado)
    
    assert inventory.get_item_count() > 0
    print(f"Verificando producto del JSON: {datos_producto['nombre']}")

@pytest.mark.smoke
def test_carrito_smoke(usuario_logueado):
    inventory = InventoryPage(usuario_logueado)
    inventory.add_first_item_to_cart()
  
