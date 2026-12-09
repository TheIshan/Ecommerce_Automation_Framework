import pytest
from selenium import webdriver
import base64
import pytest_html

from config import BASE_URL
from utilities.logger import get_logger
import re
from datetime import datetime
from pathlib import Path
SCREENSHOT_DIR = Path(__file__).resolve().parent / "screenshots"

logger = get_logger(__name__)

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser: chrome, firefox, edge"
    )


@pytest.fixture(scope="function")
def driver(request):

    browser_name = request.config.getoption("--browser").lower()

    if browser_name == "chrome":

        options = webdriver.ChromeOptions()

        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False
        })

        driver = webdriver.Chrome(options=options)

    elif browser_name == "firefox":

        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(options=options)

    elif browser_name == "edge":

        options = webdriver.EdgeOptions()
        driver = webdriver.Edge(options=options)

    else:
        raise ValueError(
            f"Unsupported browser: {browser_name}"
        )

    driver.maximize_window()

    logger.info("Browser started: %s", browser_name)

    try:
        yield driver

    finally:
        logger.info("Closing browser: %s", browser_name)
        driver.quit()


@pytest.fixture
def logged_in_user(driver):

    from pages.login_page import LoginPage
    from test_data.login_data import VALID_USERNAME, VALID_PASSWORD

    driver.get(BASE_URL)

    logger.info("Opening application")

    login = LoginPage(driver)
    login.wait_for_exact_page_title()
    login.enter_username(VALID_USERNAME)
    login.enter_password(VALID_PASSWORD)
    login.click_login()

    logger.info("User logged in successfully")

    return driver



@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    extras = getattr(report, "extras", [])

    if report.when == "call":

        if report.passed:
            logger.info("TEST PASSED: %s", item.nodeid)

        elif report.failed:
            logger.error(
                "TEST FAILED: %s\n%s",
                item.nodeid,
                report.longrepr
            )

            driver = item.funcargs.get("driver")

            if driver is None:
                driver = item.funcargs.get("logged_in_user")

            if driver is not None:

                SCREENSHOT_DIR.mkdir(
                    parents=True,
                    exist_ok=True
                )

                test_name = re.sub(
                    r"[^A-Za-z0-9_.-]+",
                    "_",
                    item.nodeid
                )

                timestamp = datetime.now().strftime(
                    "%Y%m%d_%H%M%S"
                )

                screenshot_path = (
                    SCREENSHOT_DIR /
                    f"{test_name}_{timestamp}.png"
                )

                try:
                    saved = driver.save_screenshot(
                        str(screenshot_path)
                    )

                    if saved:
                        logger.info(
                            "Screenshot saved: %s",
                            screenshot_path
                        )

                        # Attach screenshot to HTML report
                        image_data = base64.b64encode(
                            screenshot_path.read_bytes()
                        ).decode("ascii")

                        extras.append(
                            pytest_html.extras.image(
                                image_data,
                                mime_type="image/png",
                                extension="png",
                                name="Screenshot"
                            )
                        )

                        report.extras = extras

                    else:
                        logger.error("Screenshot capture failed")

                except Exception:
                    logger.exception("Screenshot capture failed")

        elif report.skipped:
            logger.warning("TEST SKIPPED: %s", item.nodeid)
