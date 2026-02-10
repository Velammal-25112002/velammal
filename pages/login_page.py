from playwright.sync_api import Page, TimeoutError
from locators.login_locator import LoginPageLocators


class LoginPage:
    """Page object handling OrangeHRM login and session cookie retrieval."""

    def __init__(self, page: Page, data):
        self.page = page
        self.data = data

    def navigate(self):
        """Navigate to OrangeHRM login page."""
        self.page.goto(self.data["urls"]["login_url"])

    def login(self, retries=2):
        """
        Login via UI and return OrangeHRM session cookie.
        Retries automatically on failure.
        """
        creds = self.data["user_credentials"]
        for attempt in range(1, retries + 1):
            try:
                # Wait for username field to appear
                self.page.wait_for_selector(LoginPageLocators.username_txt_css, timeout=60000)

                self.page.locator(LoginPageLocators.username_txt_css).fill(creds["username"])
                self.page.locator(LoginPageLocators.password_txt_css).fill(creds["password"])
                self.page.get_by_role("button", name=LoginPageLocators.login_button_role).click()

                # Wait for dashboard to confirm login
                self.page.wait_for_selector("h6:has-text('Dashboard')", timeout=60000)

                # Return OrangeHRM cookie
                for cookie in self.page.context.cookies():
                    if cookie["name"] == "orangehrm":
                        return cookie["value"]

                raise Exception("OrangeHRM session cookie not found")

            except TimeoutError as e:
                print(f"[WARN] Login attempt {attempt} failed: {e}")
                if attempt == retries:
                    self.page.screenshot(path="reports/login_timeout.png")
                    raise
