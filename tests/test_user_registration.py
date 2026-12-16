"""
Test Case: User Registration Functionality

===========================================
Test Steps
===========================================

1. Open the application in the browser.
2. Navigate to the "My Account" menu and click on "Register".
3. Enter user details:
   - First Name
   - Last Name
   - Email
   - Telephone Number
   - Password and Confirm Password
4. Accept the Privacy Policy checkbox.
5. Click on the "Continue" button.
6. Verify that the account creation confirmation message is displayed.

Expected Result:
----------------
After submitting valid details, the system should display the message:
"Your Account Has Been Created!"
"""

import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from utilities.random_data_util import RandomDataUtil
from config import Config
@pytest.mark.sanity
@pytest.mark.regression
def test_user_registration(page):
    """
        Automated Test Case: Verify that a new user can successfully register an account.
        """
    # --- Step 1: Create Page Object Instances ---
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)

    # --- Step 2: Navigate to Registration Page ---
    home_page.click_my_account()
    home_page.click_register()
    # --- Step 3: Generate Random Test Data ---
    # Using RandomDataUtil to generate random user details
    random_data = RandomDataUtil()
    first_name = random_data.get_first_name()
    last_name = random_data.get_last_name()
    email = random_data.get_email()
    phone_number = random_data.get_phone_number()
    password = random_data.get_password()

# --- Step 4: Fill Registration Form ---
    registration_page.set_first_name(first_name)
    registration_page.set_last_name(last_name)
    registration_page.set_email(email)
    registration_page.set_telephone(phone_number)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)
# --- Step 5: Accept Privacy Policy and Submit ---
    registration_page.set_privacy_policy()
    registration_page.click_continue()

# --- Step 6: Verify Account Creation Confirmation ---
    confirm_msg = registration_page.get_confirm_msg()
    expect(confirm_msg).to_contain_text("Your Account Has Been Created!")
    page.wait_for_timeout(5000)

@pytest.mark.sanity
@pytest.mark.regression
def test_user_registration_without_mandatory_fields(page):
    """
    Automated Test Case: Verify that the registration form displays appropriate warnings when mandatory fields are left empty.
    """
    # --- Step 1: Create Page Object Instances ---
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)

    # --- Step 2: Navigate to Registration Page ---
    home_page.click_my_account()
    home_page.click_register()

    # --- Step 3: Attempt to Submit the Form Without Filling Mandatory Fields ---
    registration_page.click_continue()

    # --- Step 4: Verify Warnings for Mandatory Fields ---
    privacy_warning = registration_page.get_privacy_warnings()
    field_warnings = registration_page.get_fields_warnings()
    expect(privacy_warning).to_contain_text("Warning: You must agree to the Privacy Policy!")
    expected_warnings =[
        "First Name must be between 1 and 32 characters!",
        "Last Name must be between 1 and 32 characters!",
        "E-Mail Address does not appear to be valid!",
        "Telephone must be between 3 and 32 characters!",
        "Password must be between 4 and 20 characters!",
    ]
    assert field_warnings == expected_warnings
    page.wait_for_timeout(5000)


@pytest.mark.sanity
@pytest.mark.regression
def test_user_register_with_existing_email(page):
    """
    Automated Test Case: Verify that the registration form displays an appropriate warning when attempting to register with an already registered email address.
    """
    # --- Step 1: Create Page Object Instances ---
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)

    # --- Step 2: Navigate to Registration Page ---
    home_page.click_my_account()
    home_page.click_register()

    random_data = RandomDataUtil()
    first_name = random_data.get_first_name()
    last_name = random_data.get_last_name()
    email = Config.email
    phone_number = random_data.get_phone_number()
    password = random_data.get_password()

    # --- Step 4: Fill Registration Form ---
    registration_page.set_first_name(first_name)
    registration_page.set_last_name(last_name)
    registration_page.set_email(email)
    registration_page.set_telephone(phone_number)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)
    # --- Step 5: Accept Privacy Policy and Submit ---
    registration_page.set_privacy_policy()
    registration_page.click_continue()
    page.wait_for_timeout(5000)
    # --- Step 6: Verify Warning for Already Registered Email ---
    warnings=registration_page.get_already_registered_warnings()
    expect(warnings).to_be_visible()
    expect(warnings).to_contain_text("Warning: E-Mail Address is already registered!")





















