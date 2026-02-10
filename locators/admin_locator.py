class AdminPageLocators:
    """
    Locators for elements on the Admin module pages.

    This class contains role names, XPath expressions, and CSS selectors
    used to interact with the Admin section of the application, including
    User Management, Job configuration, Pay grades, Organization settings,
    Configuration, and Localization during automated UI testing.
    """

    # ---------- Common ----------
    admin_menu_link_role = "Admin"
    add_button_role = "Add"
    save_button_role = "Save"
    search_button_role = "Search"

    # ---------- User Management ----------
    username_txt_xpath = "//div[div[label[normalize-space()='Username']]]//input"
    password_txt_xpath = "//div[div[label[normalize-space()='Password']]]//input"
    confirm_password_txt_xpath = "//div[div[label[normalize-space()='Confirm Password']]]//input"

    # ---------- Job ----------
    job_menu_link_role = "Job"
    job_title_txt_xpath = "//div[div[label[normalize-space()='Job Title']]]//input"
    job_description_txt_css = "input[placeholder='Type description here']"
    job_note_txt_css = "input[placeholder='Add note']"

    # ---------- Pay ----------
    pay_menu_link_role = "Pay"
    name_txt_xpath = "//div[div[label[normalize-space()='Name']]]//input"

    # ---------- Employment / Categories / Shifts ----------
    employment_status_link_role = "Employment Status"
    job_categories_link_role = "Job Categories"
    work_shifts_link_role = "Work Shifts"

    shift_name_txt_xpath = "//div[div[label[normalize-space()='Shift Name']]]//input"
    assigned_employees_txt_css = "input[placeholder='Type for hints...']"
    working_hours_from_dropdown_xpath = "//div[div[label[normalize-space()='From']]]"
    working_hours_to_dropdown_xpath = "//div[div[label[normalize-space()='To']]]"

    # ---------- More ----------
    more_menu_link_role = "More"
    nationalities_link_role = "Nationalities"
    qualification_link_role = "Qualification"

    # ---------- Organization ----------
    organization_menu_link_role = "Organization"
    general_information_link_role = "General Information"
    locations_link_role = "Locations"
    structure_link_role = "Structure"

    city_txt_xpath = "//div[div[label[normalize-space()='City']]]//input"
    unit_id_txt_xpath = "//div[div[label[normalize-space()='Unit Id']]]//input"
    description_txt_css = "input[placeholder='Type description here']"
    edit_toggle_xpath = "//span[contains(@class,'oxd-switch-input')]"

    # ---------- Configuration ----------
    configuration_menu_link_role = "Configuration"
    mail_sent_as_txt_xpath = "//div[div[label[normalize-space()='Mail Sent As']]]//input"
    smtp_host_txt_xpath = "//div[div[label[normalize-space()='SMTP Host']]]//input"
    smtp_port_txt_xpath = "//div[div[label[normalize-space()='SMTP Port']]]//input"
    test_email_address_txt_xpath = "//div[div[label[normalize-space()='Test Email Address']]]//input"

    # ---------- Localization ----------
    localization_menu_link_role = "Localization"
    language_packages_link_role = "Language Packages"
