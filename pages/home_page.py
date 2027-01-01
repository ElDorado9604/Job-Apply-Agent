from pages.base_page import BasePage

class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.login_link = page.locator("#login_Layer")
        self.register_link = page.locator("#register_Layer")

    def navigate_to_login(self):
        self.login_link.click()
