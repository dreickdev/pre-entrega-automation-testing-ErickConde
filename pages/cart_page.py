from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException # <-- NUEVA IMPORTACIÓN

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
        self.cart_items = (By.CLASS_NAME, "cart_item")

    def get_badge_number(self):
        """
        Devuelve el número en el badge del carrito.
        Devuelve '0' si el badge no existe (carrito vacío).
        """
        try:
            # Intenta buscar el elemento y obtener el texto
            return self.driver.find_element(*self.cart_badge).text
        except NoSuchElementException:
            # Si el elemento no se encuentra, significa que el contador es 0.
            return "0"

    def get_cart_items_count(self):
        return len(self.driver.find_elements(*self.cart_items))