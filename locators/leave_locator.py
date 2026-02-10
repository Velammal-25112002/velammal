class LeaveLocators:
    """
    Locators for elements on the Leave module pages.

    This class defines selectors and identifiers used to interact with
    the Leave menu, Entitlements section, employee name field,
    entitlement input, and action buttons during automated testing.
    """

    # Leave module main menu
    leave_menu = "Leave"

    # Entitlements button under Leave menu
    entitlement_button = "Entitlements"

    # Employee name input field (auto-suggest)
    empname = "input[placeholder='Type for hints...']"

    # Entitlement input field (XPath locator)
    entitlement = "//div[div[label[normalize-space()='Entitlement']]]//input"

    # Save button
    save_button = "Save"

    # Search button
    search_button = "Search"
