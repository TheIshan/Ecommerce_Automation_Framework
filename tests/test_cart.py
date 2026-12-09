from config import BASE_URL
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from test_data.login_data import VALID_USERNAME, VALID_PASSWORD


def test_cart_items(logged_in_user):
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

    assert cart.get_cart_items_count() == 2

    assert cart.get_cart_item_names() == [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ]

    assert cart.get_cart_item_prices() == ["$29.99", "$9.99"]

    assert cart.get_cart_item_quantities() == ["1", "1"]