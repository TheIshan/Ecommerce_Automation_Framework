from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_frame_wait(driver):

    driver.get("https://the-internet.herokuapp.com/iframe")

    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.frame_to_be_available_and_switch_to_it("mce_0_ifr")
    )

    editor = driver.find_element(By.ID, "tinymce")

    assert editor.is_displayed()

    driver.switch_to.default_content()