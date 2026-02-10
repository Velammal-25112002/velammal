"""
End-to-end test covering Login, PIM, and Admin workflows.
"""

from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.pim_page import PimPage
from pages.admin_pages import AdminPage
from resources.web_actions import DropdownSelection, Commons
from data.test_data import data


def test_verify_login_and_pim_personal_details(browser_page):
    """
    Verify successful login and perform PIM and Admin workflows.
    """

    # ---------- Initialize utilities ----------
    dropdown = DropdownSelection(browser_page)
    commons = Commons(browser_page)

    # ---------- Initialize pages ----------
    login = LoginPage(browser_page, data)
    pim = PimPage(browser_page, data)
    admin = AdminPage(browser_page, dropdown, commons, data)

    # ---------- Login ----------
    login.navigate()
    expect(browser_page).to_have_url(data["urls"]["login_url"])
    login.login()
    expect(
        browser_page.locator("h6.oxd-text--h6")
    ).to_have_text("Dashboard", timeout=10000)

    # ---------- PIM workflow ----------
    pim.navigate_to_pim()
    pim.add_employee()

    # ---------- Admin workflow ----------
    admin.add_admin_user()
    admin.add_nationality()
    admin.add_location()
