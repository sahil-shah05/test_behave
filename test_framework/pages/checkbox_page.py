import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckboxPage(BasePage):

    PATH = "/checkbox"
    TREE = (By.XPATH, "//div[contains(@class,'rc-tree-list')]")
    ALL_NODES = (By.XPATH, "//div[@role='treeitem']")
    COLLAPSED = (By.XPATH, "//span[contains(@class,'rc-tree-switcher_close')]")

    def load(self):
        self.open(self.PATH)
        self.action.find(self.TREE)

    def expand_all(self):
        for _ in range(20):
            collapsed = self.driver.find_elements(*self.COLLAPSED)
            if not collapsed:
                break
            for node in collapsed:
                try:
                    self.action.scroll_to(node)
                    self.action.js_click(node)
                except Exception:
                    break

    def visible_nodes(self):
        nodes = self.driver.find_elements(*self.ALL_NODES)
        titles = []
        for node in nodes:
            els = node.find_elements("xpath", ".//span[@class='rc-tree-title']")
            if els:
                titles.append(els[0].text)
        return titles
