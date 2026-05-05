from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DynamicPropertiesPage(BasePage):
    PATH = "/dynamic-properties"

    VISIBLE_AFTER_BTN = (By.ID, "visibleAfter")
    COLOR_CHANGE_BTN  = (By.ID, "colorChange")
    COLOR_CHANGED_BTN = (By.XPATH, "//button[@id='colorChange' and contains(@class,'text-danger')]")


    def load(self):
        self.open(self.PATH)

    def wait_for_visible_button(self):
        return self.action.wait_until_visible(
            self.VISIBLE_AFTER_BTN,
            timeout=10,
            poll=0.5,
        )

    def visible_button_text(self):
        return self.wait_for_visible_button().text

    def refresh(self):
        self.driver.refresh()

    def wait_for_color_change(self):
        return self.action.wait_until_visible(
            self.COLOR_CHANGED_BTN,
            timeout=10,
            poll=0.5,
        )