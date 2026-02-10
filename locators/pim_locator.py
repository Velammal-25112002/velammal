class PimPageLocators:
    """
    Locators for elements on the PIM (Personnel Information Management) page
    in the OrangeHRM application. These locators are used for interacting
    with the PIM page elements such as adding an employee and verifying
    success messages.
    """

    pim_menu_link_role = "PIM"
    add_button_role = "Add"
    save_button_role = "Save"
    first_name_txt_css = "input[placeholder='First Name']"
    middle_name_txt_css = "input[placeholder='Middle Name']"
    last_name_txt_css = "input[placeholder='Last Name']"  # Locator for the Last Name input field
    employee_id_txt_xpath = "//div[div[label[normalize-space()='Employee Id']]]//input"
    other_id_txt_xpath = "//div[div[label[normalize-space()='Other Id']]]//input"
    date_of_birth_txt_xpath = "//div[div[label[normalize-space()='Date of Birth']]]//input"
    test_field_txt_xpath = "//div[div[label[normalize-space()='Test_Field']]]//input"
    license_expiry_date_txt_xpath = "//div[div[label[normalize-space()='License Expiry Date']]]//input"
    drivers_license_number_txt_xpath = "//div[div[label[normalize-space()=\"Driver's License Number\"]]]//input"
    personal_details_save_button_xpath = "//h6[text()='Personal Details']/ancestor::form//button[@type='submit']"
    success_message_txt_css = ".oxd-toast-content .oxd-text--toast-title"
