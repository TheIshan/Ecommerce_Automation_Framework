from config import BASE_URL


def test_browser_commands(driver):

    # Open website
    driver.get(BASE_URL)

    # Get page title
    print("Page Title:", driver.title)

    # Get current URL
    print("Current URL:", driver.current_url)

    # Refresh website
    driver.refresh()

    # Verify website title
    assert "Swag Labs" in driver.title