class TestLogin:
    def test_login(self, home_page, login_page, settings):
        home_page.navigate_to(settings.BASE_URL)
        home_page.navigate_to_login()
        login_page.login(settings.NAUKRI_EMAIL, settings.NAUKRI_PASSWORD)