from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    # Locators
    username = (By.ID, "user-name")
    password = (By.ID, "password")
    login_button = (By.ID, "login-button")
    error_message = (By.CLASS_NAME, "error-message-container")

    def __init__(self, driver):
        self.driver = driver

    def enter_username(self, username):
        self.driver.find_element(*self.username).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    def get_error_message(self):
        return self.driver.find_element(*self.error_message).text



    def wait_for_login_button(self):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.element_to_be_clickable(self.login_button)
        )

    def wait_for_error_message(self):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.presence_of_element_located(self.error_message)
        )


    def wait_for_exact_page_title(self):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.title_is("Swag Labs")
        )

