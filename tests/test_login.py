import pytest
from config import BASE_URL
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from test_data.login_data import (
    VALID_USERNAME,
    VALID_PASSWORD,
    INVALID_PASSWORD
)



@pytest.mark.parametrize("username,password", [
    (VALID_USERNAME, VALID_PASSWORD),
    (VALID_USERNAME, INVALID_PASSWORD)
])
def test_login_scenarios(driver, username, password):

    driver.get(BASE_URL)

    login = LoginPage(driver)

    login.wait_for_exact_page_title()

    login.enter_username(username)
    login.enter_password(password)

    login.wait_for_login_button()
    login.click_login()

    if password == VALID_PASSWORD:

        inventory = InventoryPage(driver)

        inventory.wait_for_exact_inventory_url()
        inventory.wait_for_all_inventory_items_visible()

        assert inventory.get_products_title() == "Products"

    else:

        login.wait_for_error_message()

        assert "Username and password do not match" in login.get_error_message()