from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.search_jobs_button = page.locator('role=button[name="Search jobs here"]')
        self.keyword_search_input = page.locator('input[placeholder="Enter keyword / designation / companies"]')
        self.experience_input = page.locator('#experienceDD')
        self.location_input = page.locator('input[placeholder="Enter location"]')
        self.job_agent_pill = page.locator('[data-testid="job-agent-pill"]')
        self.notifications_button = page.locator('role=button[name="Notifications, 7 unread"]')
        self.profile_menu_button = page.locator('role=button[name="Open profile menu"]')
        self.view_profile_link = page.locator('role=link[name="View profile"]')
        self.search_appearances_link = page.locator('role=link[name="Search appearances 966, new"]')
        self.recruiter_actions_link = page.locator('role=link[name="Recruiter actions 26, new"]')
        self.applies_tab = page.locator('role=tab[name="Applies (39)"]')
        self.handpicked_tab = page.locator('role=tab[name="Handpicked for you (34)"]')
        self.preferences_tab = page.locator('role=tab[name="Preferences (66)"]')
        self.you_might_like_tab = page.locator('role=tab[name="You might like (74)"]')
        self.next_jobs_button = page.locator('role=button[name="Next jobs"]')
        self.next_slides_button = page.locator('role=button[name="Next slides"]')
        self.next_blogs_button = page.locator('role=button[name="Next blogs"]')
