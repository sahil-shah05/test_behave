from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class BookStorePage(BasePage):
    PATH = "/books"

    BOOK_ROWS = (By.XPATH, "//table//tbody/tr")
    TITLE_CELL = (By.XPATH, ".//td[2]//a")
    AUTHOR_CELL = (By.XPATH, ".//td[3]")
    PUBLISHER_CELL = (By.XPATH, ".//td[4]")

    def load(self):
        self.open(self.PATH)

    def get_displayed_books(self):
        rows = self.action.find_all(self.BOOK_ROWS)
        books = []
        for row in rows:
            title = row.find_element(*self.TITLE_CELL).text.strip()
            author = row.find_element(*self.AUTHOR_CELL).text.strip()
            publisher = row.find_element(*self.PUBLISHER_CELL).text.strip()
            if title:
                books.append({
                    "title": title,
                    "author": author,
                    "publisher": publisher,})
        return books

