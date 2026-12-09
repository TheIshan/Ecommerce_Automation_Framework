from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    # Locators
    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")
    continue_button = (By.ID, "continue")
    overview_items = (By.CLASS_NAME, "cart_item")
    overview_item_names = (By.CLASS_NAME, "inventory_item_name")
    overview_item_prices = (By.CLASS_NAME, "inventory_item_price")
    item_total = (By.CLASS_NAME, "summary_subtotal_label")
    tax = (By.CLASS_NAME, "summary_tax_label")
    total = (By.CLASS_NAME, "summary_total_label")
    finish_button = (By.ID, "finish")
    complete_header = (By.CLASS_NAME, "complete-header")
    back_home_button = (By.ID, "back-to-products")

    def __init__(self, driver):
        self.driver = driver

    def enter_first_name(self, name):
        self.driver.find_element(*self.first_name).send_keys(name)

    def enter_last_name(self, name):
        self.driver.find_element(*self.last_name).send_keys(name)

    def enter_postal_code(self, code):
        self.driver.find_element(*self.postal_code).send_keys(code)

    def click_continue(self):
        self.driver.find_element(*self.continue_button).click()

    def get_overview_items_count(self):
        elements = self.driver.find_elements(*self.overview_items)
        return len(elements)

    def get_overview_item_names(self):
        elements = self.driver.find_elements(*self.overview_item_names)
        return [element.text for element in elements]

    def get_overview_item_prices(self):
        elements = self.driver.find_elements(*self.overview_item_prices)
        return [element.text for element in elements]

    def wait_for_checkout_page(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.url_to_be("https://www.saucedemo.com/checkout-step-one.html")
        )

    def wait_for_checkout_overview(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.url_to_be("https://www.saucedemo.com/checkout-step-two.html")
        )

    def get_item_total(self):
        return self.driver.find_element(*self.item_total).text

    def get_tax(self):
        return self.driver.find_element(*self.tax).text

    def get_total(self):
        return self.driver.find_element(*self.total).text

    def click_finish(self):
        self.driver.find_element(*self.finish_button).click()

    def wait_for_order_completion(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.url_to_be("https://www.saucedemo.com/checkout-complete.html")
        )

    def get_complete_header(self):
        return self.driver.find_element(*self.complete_header).text

    def click_back_home(self):
        self.driver.find_element(*self.back_home_button).click()