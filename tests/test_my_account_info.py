import time

import pytest
from playwright.sync_api import expect

from config import Config
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.logout_page import LogoutPage
from pages.my_accounts import MyAccount


@pytest.mark.sanity
@pytest.mark.regression
def test_my_account_edit_info(page):
    """
    Automated Test Case: Verify that the My Account edit info functionality works correctly."""

    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account = MyAccount(page)
    # --- Step 1: Navigate to Login Page ---
    home_page.click_my_account()
    home_page.click_login()
    # --- Step 2: Enter Invalid Credentials ---
    login_page.set_email(Config.email)
    login_page.set_password(Config.password)
    login_page.click_login()
    # Wait for the page to load completely after login
    time.sleep(5)
    # --- Step 3: Verify Successful Login ---
    # Expect the "My Account" page heading to be visible
    expect(my_account.account_page_heading()).to_be_visible(timeout=3000)
    # --- Step 4: Verify My Account Dropdown ---
    my_account.click_my_account_dropdown()
    # ---step 5: Verify My Account Option ---
    expect(my_account.get_my_account_option()).to_be_visible(timeout=3000)
    # --- Step 6: Click My Account Option ---
    my_account.click_my_account_option_dropdown()
    # --- Step 7: click Edit Account Info Link ---
    my_account.click_edit_account_info_link()
    # --- Step 8: Verify My Account Information Heading ---
    expect(my_account.get_my_account_info_heading()).to_be_visible(timeout=3000)

@pytest.mark.sanity
@pytest.mark.regression
def test_right_col_edit_account(page):
    """
    Automated Test Case: Verify that the right column Edit Account link functionality works correctly."""

    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account = MyAccount(page)
    # --- Step 1: Navigate to Login Page ---
    home_page.click_my_account()
    home_page.click_login()
    # --- Step 2: Enter Invalid Credentials ---
    login_page.set_email(Config.email)
    login_page.set_password(Config.password)
    login_page.click_login()
    # Wait for the page to load completely after login
    time.sleep(5)
    # --- Step 3: Verify Successful Login ---
    # Expect the "My Account" page heading to be visible
    expect(my_account.account_page_heading()).to_be_visible(timeout=3000)
    # --- Step 4: Click Right Column Edit Account Link ---
    my_account.click_right_col_edit_account()
    # --- Step 5: Verify My Account Information Heading ---
    expect(my_account.get_my_account_info_heading()).to_be_visible(timeout=3000)


@pytest.mark.sanity
@pytest.mark.regression
def test_my_account_info_site_map(page):
    """
    Automated Test Case: Verify that the My Account Information link in Site Map functionality works correctly."""

    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account = MyAccount(page)
    # --- Step 1: Navigate to Login Page ---
    home_page.click_my_account()
    home_page.click_login()
    # --- Step 2: Enter Invalid Credentials ---
    login_page.set_email(Config.email)
    login_page.set_password(Config.password)
    login_page.click_login()
    # Wait for the page to load completely after login
    time.sleep(5)
    # --- Step 3: Verify Successful Login ---
    # Expect the "My Account" page heading to be visible
    expect(my_account.account_page_heading()).to_be_visible(timeout=3000)
    # --- Step 4: Click My Account Information Link in Site Map ---
    my_account.click_site_map()
    # --- Step 5: click my account info link in site map ---
    my_account.click_my_account_info_site_map()
    # --- Step 6: Verify My Account Information Heading ---
    expect(my_account.get_my_account_info_heading()).to_be_visible(timeout=3000)

@pytest.mark.sanity
def test_edit_account_info_fields(page):
    """
    Automated Test Case: Verify that the Edit Account Information fields can be filled correctly."""

    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account = MyAccount(page)
    logout_page = LogoutPage(page)
    # --- Step 1: Navigate to Login Page ---
    home_page.click_my_account()
    home_page.click_login()
    # --- Step 2: Enter Invalid Credentials ---
    login_page.set_email(Config.email1)
    login_page.set_password(Config.password1)
    login_page.click_login()
    # Wait for the page to load completely after login
    time.sleep(5)
    # --- Step 3: Verify Successful Login ---
    # Expect the "My Account" page heading to be visible
    expect(my_account.account_page_heading()).to_be_visible(timeout=3000)
    # --- Step 4: Click Right Column Edit Account Link ---
    my_account.click_right_col_edit_account()
    # --- Step 5: Verify My Account Information Heading ---
    expect(my_account.get_my_account_info_heading()).to_be_visible(timeout=3000)
    # --- Step 6: Fill in the Edit Account Information fields ---
    my_account.set_first_name(Config.first_names)
    my_account.set_last_name(Config.last_names)
    my_account.set_email(Config.emails)
    my_account.set_telephone(Config.telephone_number)
    my_account.click_continue_button()
    # --- Step 7: Verify Success Message ---
    expect(my_account.success_msg_account_info).to_be_visible(timeout=3000)
    # ---step 8: logout from the account ---
    my_account.click_my_account_dropdown()
    my_account.click_logout()
    logout_page.click_continue()
    # --- Step 9: Verify Navigation to Home Page by Checking Page Title ---
    expect(page).to_have_title("Your Store")
    #--- Step 10: Verify that the old account information is not displayed ---
    home_page.click_my_account()
    home_page.click_login()
    login_page.set_email(Config.email1)
    login_page.set_password(Config.password1)
    login_page.click_login()
    time.sleep(5)
    #--- Step 11: Verify Successful Login ---
    expect(login_page.get_login_error()).to_be_visible(timeout=3000)
    #--- Step 12: Verify that the new account information is displayed ---
    my_account.click_my_account_dropdown()
    my_account.click_login_dropdown()
    login_page.set_email(Config.emails)
    login_page.set_password(Config.password1)
    login_page.click_login()
    time.sleep(5)
    #--- Step 13: Verify Successful Login ---
    expect(my_account.account_page_heading()).to_be_visible(timeout=3000)

