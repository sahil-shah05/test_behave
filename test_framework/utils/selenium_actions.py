from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    ElementNotVisibleException,
)

TIMEOUT = 10


class SeleniumActions:

    def __init__(self, driver):
        self.driver = driver

    def wait(self, timeout=TIMEOUT):
        return WebDriverWait(
            self.driver, timeout,
            ignored_exceptions=[StaleElementReferenceException]
        )

    def find(self, locator):
        return self.wait().until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        self.wait().until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait().until(EC.element_to_be_clickable(locator)).click()

    def click_element(self, element):
        self.wait().until(EC.element_to_be_clickable(element))
        element.click()

    def scroll_to(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def js_click(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    def is_present(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def wait_until_gone(self, locator, timeout=TIMEOUT):
        WebDriverWait(self.driver, timeout).until_not(
            EC.presence_of_element_located(locator)
        )

    def wait_until_visible(self, locator, timeout=10, poll=0.5):
        return WebDriverWait(
            self.driver,
            timeout=timeout,
            poll_frequency=poll,
            ignored_exceptions=[
                NoSuchElementException,
                StaleElementReferenceException,
                ElementNotVisibleException,
            ],
        ).until(EC.visibility_of_element_located(locator))
