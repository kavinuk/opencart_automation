import time

import pytest
from playwright.sync_api import expect

from config import Config
from pages.home_page import HomePage
from pages.login_page import LoginPage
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
