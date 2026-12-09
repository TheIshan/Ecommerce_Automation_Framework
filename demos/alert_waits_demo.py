from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_alert_wait(driver):

    driver.get("https://the-internet.herokuapp.com/javascript_alerts")

    driver.find_element(
        By.XPATH, "//button[text()='Click for JS Alert']"
    ).click()

    wait = WebDriverWait(driver, 10)

    alert = wait.until(
        EC.alert_is_present()
    )

    assert alert.text == "I am a JS Alert"

    alert.accept()