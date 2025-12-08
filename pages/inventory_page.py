from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.page_title = (By.CLASS_NAME, "title")
        self.inventory_items = (By.CLASS_NAME, "inventory_item")
        self.add_btn = (By.XPATH, "(//button[text()='Add to cart'])[1]")
        self.cart_link = (By.CLASS_NAME, "shopping_cart_link")
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
        self.add_backpack_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.add_bikelight_btn = (By.ID, "add-to-cart-sauce-labs-bike-light")

    def get_title(self):
        return self.driver.find_element(*self.page_title).text

    def get_item_count(self):
        return len(self.driver.find_elements(*self.inventory_items))

    def add_first_item_to_cart(self):
        self.driver.find_element(*self.add_btn).click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_link).click()


    def get_cart_badge_text(self):
        """Devuelve el número del icono del carrito. Retorna '0' si está vacío."""
        try:
            return self.driver.find_element(*self.cart_badge).text
        except:
            return "0"

    def add_backpack_to_cart(self):
        """Agrega específicamente la mochila"""
        self.driver.find_element(*self.add_backpack_btn).click()

    def add_bike_light_to_cart(self):
        """Agrega específicamente la luz de bicicleta"""
        self.driver.find_element(*self.add_bikelight_btn).click()