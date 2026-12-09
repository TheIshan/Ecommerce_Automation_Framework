from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    # Locators
    products_title = (By.CLASS_NAME, "title")
    inventory_items = (By.CLASS_NAME, "inventory_item")
    add_to_cart_button = (By.ID, "add-to-cart-sauce-labs-backpack")
    cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
    add_to_cart_bike_light = (By.ID, "add-to-cart-sauce-labs-bike-light")
    shopping_cart_link = (By.CLASS_NAME, "shopping_cart_link")
    menu_button = (By.ID, "react-burger-menu-btn")
    logout_link = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver

    def get_products_title(self):
        return self.driver.find_element(*self.products_title).text

    def add_backpack_to_cart(self):
        self.driver.find_element(*self.add_to_cart_button).click()

    def add_bike_light_to_cart(self):
        self.driver.find_element(*self.add_to_cart_bike_light).click()

    def wait_for_exact_inventory_url(self):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.url_to_be("https://www.saucedemo.com/inventory.html")
        )

    def wait_for_all_inventory_items_visible(self):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.visibility_of_all_elements_located(self.inventory_items)
        )

    def wait_for_cart_count(self, count):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.text_to_be_present_in_element(
                self.cart_badge, count
            )
        )

    def get_cart_count(self):
        return self.driver.find_element(*self.cart_badge).text

    def click_shopping_cart(self):
        self.driver.find_element(*self.shopping_cart_link).click()

    def click_menu(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.element_to_be_clickable(self.menu_button)
        ).click()

    def click_logout(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.element_to_be_clickable(self.logout_link)
        ).click()