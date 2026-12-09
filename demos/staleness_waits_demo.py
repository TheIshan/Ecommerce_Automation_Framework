from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_staleness_wait(driver):

    driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

    driver.find_element(
        By.XPATH, "//button[text()='Add Element']"
    ).click()

    old_element = driver.find_element(
        By.CLASS_NAME, "added-manually"
    )

    old_element.click()

    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.staleness_of(old_element)
    )

    assert len(driver.find_elements(
        By.CLASS_NAME, "added-manually"
    )) == 0