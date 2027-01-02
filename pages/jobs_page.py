from pages.base_page import BasePage


class JobsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.job_search_toggle = page.locator('role=button[name="Search jobs here"]')
        self.keyword_input = page.locator('input[placeholder="Enter keyword / designation / companies"]')
        self.experience_input = page.locator('#experienceDD')
        self.location_input = page.locator('input[placeholder="Enter location"]')
        self.notifications_button = page.locator('role=button[name="Notifications, 7 unread"]')
        self.profile_menu_button = page.locator('role=button[name="Open profile menu"]')
        self.add_to_profile_button = page.locator('role=button[name="Add to profile"]')
        self.handpicked_jobs_tab = page.locator('role=tab[name="Handpicked for you (34)"]')
        self.preferences_tab = page.locator('role=tab[name="Preferences (66)"]')
        self.next_jobs_button = page.locator('role=button[name="Next jobs"]')
        self.update_profile_link = page.locator('role=link[name="Update Profile"]')
        self.next_blogs_button = page.locator('role=button[name="Next blogs"]')
