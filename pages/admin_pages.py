from playwright.sync_api import Page
from locators.admin_locator import AdminPageLocators
from resources.web_actions import DropdownSelection, Commons


class AdminPage:
    """
    Page Object Model (POM) class for Admin page operations.
    """

    def __init__(
        self,
        page: Page,
        dropdown_selection: DropdownSelection,
        commons: Commons,
        data: dict
    ):
        self.page = page
        self.dropdown = dropdown_selection
        self.commons = commons
        self.data = data

    def add_admin_user(self):
        """
        Add a new admin user using provided test data.
        """
        user = self.data["admin_user"]

        btn_add = self.page.get_by_role(
            "button", name=AdminPageLocators.add_button_role
        )
        btn_save = self.page.get_by_role(
            "button", name=AdminPageLocators.save_button_role
        )

        txt_username = self.page.locator(AdminPageLocators.username_txt_xpath)
        txt_password = self.page.locator(AdminPageLocators.password_txt_xpath)
        txt_confirm_password = self.page.locator(
            AdminPageLocators.confirm_password_txt_xpath
        )

        btn_add.click()

        self.dropdown.select("User Role", user["role"])
        self.dropdown.select("Status", user["status"])

        txt_username.fill(user["username"])
        txt_password.fill(user["password"])
        txt_confirm_password.fill(user["password"])

        btn_save.click()

    def add_nationality(self):
        """
        Add a new nationality.
        """
        user = self.data["nationalities_user"]

        self.page.get_by_role(
            "link", name=AdminPageLocators.nationalities_link_role
        ).click()

        self.page.get_by_role(
            "button", name=AdminPageLocators.add_button_role
        ).click()

        self.page.locator(AdminPageLocators.name_txt_xpath).fill(user["name"])

        self.page.get_by_role(
            "button", name=AdminPageLocators.save_button_role
        ).click()

    def add_location(self):
        """
        Add a new organization location.
        """
        user = self.data["organization_user"]

        self.page.get_by_role(
            "link", name=AdminPageLocators.organization_menu_link_role
        ).click()

        self.page.get_by_role(
            "link", name=AdminPageLocators.locations_link_role
        ).click()

        self.page.get_by_role(
            "button", name=AdminPageLocators.add_button_role
        ).click()

        self.page.locator(AdminPageLocators.name_txt_xpath).fill(user["name"])
        self.page.locator(AdminPageLocators.city_txt_xpath).fill(user["city"])

        self.page.get_by_role(
            "button", name=AdminPageLocators.save_button_role
        ).click()
