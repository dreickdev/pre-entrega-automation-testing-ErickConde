from behave import given, when, then, use_step_matcher
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from selenium.webdriver.common.by import By

use_step_matcher("re")

@given('que estoy en la página de login de SauceDemo')
def step_open_login(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.driver.get("https://www.saucedemo.com/")

@when('ingreso el usuario "(?P<user>.*)" y contraseña "(?P<password>.*)"')
def step_enter_credentials(context, user, password):
    context.login_page.login(user, password)

@given('inicio sesión con usuario "(?P<user>.*)" y contraseña "(?P<password>.*)"')
def step_login_background(context, user, password):
    context.login_page = LoginPage(context.driver)
    context.login_page.login(user, password)

@then('debería ver la página de inventario con el título "(?P<expected_title>.*)"')
def step_verify_inventory(context, expected_title):
    inventory_page = InventoryPage(context.driver)
    actual_title = inventory_page.get_title() 
    assert actual_title == expected_title, f"Esperaba {expected_title}, pero obtuve {actual_title}"

@then('debería ver un mensaje de error que contiene "(?P<error_message>.*)"')
def step_verify_error(context, error_message):
    error_element = context.driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']")
    assert error_message in error_element.text, f"El mensaje '{error_message}' no aparece."