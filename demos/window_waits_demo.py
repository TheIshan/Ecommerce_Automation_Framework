from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_new_window_wait(driver):

    driver.get("https://the-internet.herokuapp.com/windows")

    driver.find_element(By.LINK_TEXT, "Click Here").click()

    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.number_of_windows_to_be(2)
    )

    assert len(driver.window_handles) == 2