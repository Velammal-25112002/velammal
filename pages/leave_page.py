from playwright.sync_api import Page
from locators.leave_locator import LeaveLocators

class LeavePage:

    def __init__(self, page: Page, dropdownSelection, data):

        self.page = page
        self.data = data
        self.dropdown = dropdownSelection

        # Buttons
        self.btn_leave = page.get_by_role("link", name=LeaveLocators.leave_menu)
        self.btn_entitlements = page.get_by_role("menuitem", name=LeaveLocators.entitlement_button)
        self.btn_save = page.get_by_role("button", name=LeaveLocators.save_button)

        # Input fields
        self.txt_empName = page.locator(LeaveLocators.empname)
        self.txt_entitlement = page.locator(LeaveLocators.entitlement)

    def add_entitlement(self):

        leave_data = self.data["leave"]
        self.btn_leave.click()
        self.btn_entitlements.click()
        self.txt_empName.fill(leave_data["employee_name"])
        self.dropdown("Leave Type", leave_data["leave_type"])
        self.dropdown("Leave Period", leave_data["leave_period"])
        self.txt_entitlement.fill(str(leave_data["entitlement"]))
        self.btn_save.click()

    def employee_entitlement(self):
        leave_data = self.data["leave"]
        self.txt_empName.fill(leave_data["employee_name"])
        self.dropdown("Leave Type", leave_data["leave_type"])
        self.dropdown("Leave Period", leave_data["leave_period"])