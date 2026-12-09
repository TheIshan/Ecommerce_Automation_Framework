from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    cart_items = (By.CLASS_NAME, "cart_item")
    cart_item_names = (By.CLASS_NAME, "inventory_item_name")
    cart_item_prices = (By.CLASS_NAME, "inventory_item_price")
    cart_item_quantities = (By.CLASS_NAME, "cart_quantity")
    checkout_button = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver

    def get_cart_items(self):
        return self.driver.find_elements(*self.cart_items)

    def get_cart_items_count(self):
        return len(self.get_cart_items())

    def wait_for_cart_page(self):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.url_to_be("https://www.saucedemo.com/cart.html")
        )

    def wait_for_cart_items(self):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.visibility_of_all_elements_located(self.cart_items)
        )

    def get_cart_item_names(self):
        elements = self.driver.find_elements(*self.cart_item_names)

        return [element.text for element in elements]

    def get_cart_item_prices(self):
        elements = self.driver.find_elements(*self.cart_item_prices)

        return [element.text for element in elements]

    def get_cart_item_quantities(self):
        elements = self.driver.find_elements(*self.cart_item_quantities)

        return [element.text for element in elements]

    def click_checkout(self):
        self.driver.find_element(*self.checkout_button).click()