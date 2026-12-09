

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

import pytest
from test_data.checkout_data import CHECKOUT_CUSTOMERS

@pytest.mark.parametrize(
    "first_name,last_name,postal_code",
    CHECKOUT_CUSTOMERS
)
def test_checkout_information(logged_in_user, first_name, last_name, postal_code):
    driver = logged_in_user

    inventory = InventoryPage(driver)

    inventory.wait_for_exact_inventory_url()
    inventory.wait_for_all_inventory_items_visible()

    inventory.add_backpack_to_cart()
    inventory.add_bike_light_to_cart()

    inventory.click_shopping_cart()
    cart = CartPage(driver)

    cart.wait_for_cart_page()
    cart.wait_for_cart_items()

    cart.click_checkout()
    checkout = CheckoutPage(driver)

    checkout.wait_for_checkout_page()
    checkout.enter_first_name(first_name)
    checkout.enter_last_name(last_name)
    checkout.enter_postal_code(postal_code)
    checkout.click_continue()
    checkout.wait_for_checkout_overview()
    assert checkout.get_overview_items_count() == 2

    assert checkout.get_overview_item_names() == [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ]

    assert checkout.get_overview_item_prices() == [
        "$29.99",
        "$9.99"
    ]
    # Price calculation validation

    assert checkout.get_item_total() == "Item total: $39.98"

    assert checkout.get_tax() == "Tax: $3.20"

    assert checkout.get_total() == "Total: $43.18"

    # Complete order

    checkout.click_finish()

    checkout.wait_for_order_completion()

    assert checkout.get_complete_header() == "Thank you for your order!"

    # Return to inventory page

    checkout.click_back_home()

    inventory.wait_for_exact_inventory_url()

    # Logout

    inventory.click_menu()
    inventory.click_logout()

    assert driver.current_url == "https://www.saucedemo.com/"
