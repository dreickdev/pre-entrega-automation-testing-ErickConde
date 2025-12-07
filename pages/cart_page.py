from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
        self.cart_items = (By.CLASS_NAME, "cart_item")

    def get_badge_number(self):
        return self.driver.find_element(*self.cart_badge).text

    def get_cart_items_count(self):
        return len(self.driver.find_elements(*self.cart_items))