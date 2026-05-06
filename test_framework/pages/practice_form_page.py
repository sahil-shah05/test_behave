from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class PracticeFormPage(BasePage):
    PATH = "/automation-practice-form"

    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")
    MOBILE = (By.ID, "userNumber")
    SUBMIT_BTN = (By.ID, "submit")
    INVALID_COLOR = "rgb(220, 53, 69)"
    GENDER_MALE_LABEL = (By.XPATH, "//label[@for='gender-radio-1']")
    MODAL_TITLE = (By.ID, "example-modal-sizes-title-lg")
    MODAL_CLOSE_BTN = (By.ID, "closeLargeModal")
    MODAL_TABLE_ROWS = (By.XPATH, "//div[contains(@class,'table-responsive')]//tbody/tr")


    def load(self):
        self.open(self.PATH)

    def submit_form(self):
        btn = self.action.find(self.SUBMIT_BTN)
        self.action.scroll_to(btn)
        self.action.js_click(btn)

    def enter_first_name(self, value):
        self.action.find(self.FIRST_NAME).send_keys(value)

    def enter_last_name(self, value):
        self.action.find(self.LAST_NAME).send_keys(value)

    def enter_mobile(self, value):
        self.action.find(self.MOBILE).send_keys(value)

    def is_field_invalid(self, locator):
        element = self.action.find(locator)
        border_color = self.driver.execute_script(
            "return window.getComputedStyle(arguments[0]).borderColor;",
            element,
        )
        return border_color == self.INVALID_COLOR

    def select_gender_male(self):
        self.action.click(self.GENDER_MALE_LABEL)

    def enter_email(self, value):
        field = self.action.find(self.EMAIL)
        field.clear()
        field.send_keys(value)

    def is_modal_displayed(self):
        return self.action.find(self.MODAL_TITLE).is_displayed()

    def get_modal_title(self):
        return self.action.find(self.MODAL_TITLE).text

    def get_modal_value(self, label):

        rows = self.action.find_all(self.MODAL_TABLE_ROWS)
        for row in rows:
            cells = row.find_elements(*(By.TAG_NAME, "td"))
            if cells and cells[0].text.strip() == label:
                return cells[1].text.strip()
        return None

    def close_modal(self):
        self.action.click(self.MODAL_CLOSE_BTN)

    def is_present_modal(self):
        return self.action.is_present(self.MODAL_TITLE, timeout=3)

