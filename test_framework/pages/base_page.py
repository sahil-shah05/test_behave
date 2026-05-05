from utils.selenium_actions import SeleniumActions


class BasePage:

    URL = "https://demoqa.com"

    def __init__(self, driver):
        self.driver = driver
        self.action = SeleniumActions(driver)

    def open(self, path):
        self.driver.get(self.URL + path)
