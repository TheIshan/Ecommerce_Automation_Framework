from config import BASE_URL
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from test_data.login_data import VALID_USERNAME, VALID_PASSWORD


def test_add_backpack_to_cart(logged_in_user):
    driver = logged_in_user

    inventory = InventoryPage(driver)

    inventory.wait_for_exact_inventory_url()
    inventory.wait_for_all_inventory_items_visible()
    inventory.add_backpack_to_cart()
    inventory.wait_for_cart_count("1")

    assert inventory.get_cart_count() == "1"

    inventory.add_bike_light_to_cart()

    inventory.wait_for_cart_count("2")

    assert inventory.get_cart_count() == "2"

