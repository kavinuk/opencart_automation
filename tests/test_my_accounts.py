import time

import pytest
from playwright.sync_api import expect

from config import Config
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_accounts import MyAccount


@pytest.mark.sanity
@pytest.mark.regression
def test_my_account_dropdown(page):
    """
    Automated Test Case: Verify that the My Account dropdown is functional and displays the correct options."""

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


@pytest.mark.sanity
@pytest.mark.regression
def test_my_account_site_map(page):
    """
    Automated Test Case: Verify that the My Account link in the site map is functional and navigates to the correct page.
    """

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
    # --- Step 4: Verify Site Map Link ---
    my_account.click_site_map()
    # ---step 5: click My Account link in Site Map ---
    my_account.click_my_account_site_map()
    # ---step 6: Verify My Account Page Heading ---
    expect(my_account.account_page_heading()).to_be_visible(timeout=3000)

@pytest.mark.sanity
def test_my_account_order_history(page):
    """
    Automated Test Case: Verify that the Order History link in the right column is functional and navigates to the correct page.
    """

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
    # --- Step 4: Verify Order History Link in Right Column ---
    my_account.click_right_col_order_history()
    # ---step 5: click My Account link in Right Column ---
    my_account.click_right_col_my_account()
    #step 6: Verify My Account Page Heading ---
    # Expect the "My Account" page heading to be visible
    expect(my_account.account_page_heading()).to_be_visible(timeout=3000)


@pytest.mark.sanity
def test_my_account_breadcrumbs(page):
    """
    Automated Test Case: Verify that the breadcrumbs on the My Account page are functional and navigate to the correct pages.
    """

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
    # --- Step 4: Verify Breadcrumbs ---
    expect(my_account.get_breadcrumb_items()).to_have_count(2, timeout=3000)
    expect(my_account.get_breadcrumb_home_link()).to_be_visible(timeout=3000)
    expect(my_account.get_breadcrumb_account_link()).to_contain_text("Account", timeout=3000)