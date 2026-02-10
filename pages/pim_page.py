from playwright.sync_api import Page
from locators.pim_locator import PimPageLocators
from resources.web_actions import DropdownSelection


class PimPage:
    """
    Page Object Model (POM) class for the PIM (Personnel Information Management) page.

    This class contains actions related to navigating to the PIM section,
    adding an employee, selecting dropdowns, and retrieving success messages.
    """

    def __init__(self, page: Page, data, dropdown_selection: DropdownSelection = None):
        """
        Initialize the PimPage object.

        Args:
            page (Page): Playwright Page instance.
            data (dict): Test data containing employee details.
            dropdown_selection (DropdownSelection, optional): Dropdown utility.
        """
        self.page = page
        self.data = data
        self.dropdown = dropdown_selection

    def navigate_to_pim(self):
        """
        Navigate to the PIM page using the PIM menu link.
        """
        pim_menu = self.page.get_by_role("link", name=PimPageLocators.pim_menu_link_role)
        pim_menu.wait_for(state="visible", timeout=5000)
        pim_menu.click()

    def add_employee(self):
        """
        Add a new employee using the provided employee data.

        Steps performed:
        - Click Add Employee button
        - Fill employee personal and identification details
        - Fill dropdowns if provided
        - Save employee information
        """
        employee = self.data["pim_user"]
        add_button = self.page.get_by_role("button", name=PimPageLocators.add_button_role)
        save_button = self.page.get_by_role("button", name=PimPageLocators.save_button_role)
        first_name_input = self.page.locator(PimPageLocators.first_name_txt_css)
        middle_name_input = self.page.locator(PimPageLocators.middle_name_txt_css)
        last_name_input = self.page.locator(PimPageLocators.last_name_txt_css)
        employee_id_input = self.page.locator(PimPageLocators.employee_id_txt_xpath)
        other_id_input = self.page.locator(PimPageLocators.other_id_txt_xpath)
        date_of_birth_input = self.page.locator(PimPageLocators.date_of_birth_txt_xpath)
        license_expiry_date_input = self.page.locator(PimPageLocators.license_expiry_date_txt_xpath)
        drivers_license_input = self.page.locator(PimPageLocators.drivers_license_number_txt_xpath)
        test_field_input = self.page.locator(PimPageLocators.test_field_txt_xpath)

        # Click Add
        add_button.wait_for(state="visible", timeout=5000)
        add_button.click()
        self.page.wait_for_timeout(500)  # Wait for the form to render

        # Fill first name, middle name, last name
        first_name_input.fill(employee["first_name"])
        middle_name_input.fill(employee["middle_name"])
        last_name_input.fill(employee["last_name"])
        employee_id_input.fill(employee["employee_id"])
        save_button.wait_for(state="visible", timeout=5000)
        save_button.click()

        # Fill remaining fields

        other_id_input.fill(employee["other_id"])
        date_of_birth_input.fill(employee["date_of_birth"])
        license_expiry_date_input.fill(employee["license_expiry_date"])
        drivers_license_input.fill(employee["drivers_license_number"])
        test_field_input.fill(employee["test_field"])

        # Fill dropdowns if utility is provided
        if self.dropdown:
            self.dropdown.select("Nationality", employee["nationality"])
            self.dropdown.select("Marital Status", employee["marital_status"])
            self.dropdown.select("Blood Type", employee["blood_type"])
            self.dropdown.select("Gender", employee["gender"])

    def get_success_message(self):
        """
        Retrieve the success message displayed after saving employee details.

        Returns:
            str: Success message text.
        """
        success_message = self.page.locator(PimPageLocators.success_message_txt_css)
        success_message.wait_for(state="visible", timeout=5000)
        return success_message.text_content()
