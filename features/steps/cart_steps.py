from behave import when, then, use_step_matcher
from pages.inventory_page import InventoryPage

use_step_matcher("re")

@when('agrego el producto "(?P<product_name>.*)" al carrito')
def step_add_product(context, product_name):
    inventory = InventoryPage(context.driver)
    
    if "Backpack" in product_name:
        inventory.add_backpack_to_cart()
    elif "Bike Light" in product_name:
        inventory.add_bike_light_to_cart()
    else:
    
        inventory.add_first_item_to_cart()

@then('el icono del carrito debería mostrar "(?P<count>.*)"')
def step_verify_cart_badge(context, count):
    inventory = InventoryPage(context.driver)
    assert inventory.get_cart_badge_text() == count