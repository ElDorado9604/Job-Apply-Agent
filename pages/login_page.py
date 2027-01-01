from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.form = page.locator("form[name='login-form']")
        self.username_input = page.locator("input[aria-label='Email ID / Username']")
        self.password_input = page.locator("input[aria-label='Password']")
        self.forgot_password_link = page.locator("div.forgot-pass")
        self.login_button = page.locator("button.loginButton[type='submit']")
        self.error_message = page.locator("div[role='alert']")

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()