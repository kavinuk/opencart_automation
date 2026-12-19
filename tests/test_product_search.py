"""
Test Case: Product Search Functionality

===========================================
Test Steps
===========================================

1. Open the application in the browser.
2. Locate the search box on the Home page.
3. Enter a valid product name (for example, "iPhone") in the search box.
4. Click on the "Search" button.
5. Verify that the Search Results page is displayed.
6. Check if the searched product name appears in the list of search results.

Expected Result:
----------------
The Search Results page should appear, and the searched product should be
visible in the search results list.
"""
import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from config import Config
from pages.login_page import LoginPage
from pages.my_accounts import MyAccount
@pytest.mark.sanity
@pytest.mark.regression
def test_product_search(page):
    home_page = HomePage(page)
    search_results = SearchResultsPage(page)
    product_name = Config.product_name

    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)

    expect(search_results.get_search_page_header()).to_be_visible(timeout=4000)
    expect(search_results.is_products_present(product_name)).to_be_visible(timeout=4000)

@pytest.mark.sanity
def test_not_present_product(page):
    """
    Validate searching with a non existing Product Name
    """
    home_page = HomePage(page)
    search_results = SearchResultsPage(page)
    product_name = Config.invalid_product_name

    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)

    not_ava_product=search_results.get_msg_no_product()
    expect(not_ava_product).to_contain_text("There is no product that matches the search criteria.",timeout=4000)

@pytest.mark.sanity
def test_product_empty_search(page):
    """
    Validate searching with an empty Product Name
    """
    home_page = HomePage(page)
    search_results = SearchResultsPage(page)
    product_name = ""

    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)

    not_ava_product=search_results.get_msg_no_product()
    expect(not_ava_product).to_contain_text("There is no product that matches the search criteria.",timeout=4000)


@pytest.mark.sanity
def test_search_after_login(page):
    """
    Validate searching after login
    """
    home_page = HomePage(page)
    search_results = SearchResultsPage(page)
    login_page = LoginPage(page)
    my_account = MyAccount(page)
    product_name = Config.product_name

    home_page.click_my_account()
    home_page.click_login()
    login_page.set_email(Config.email)
    login_page.set_password(Config.password)
    login_page.click_login()
    expect(my_account.account_page_heading()).to_be_visible(timeout=4000)

    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)

    expect(search_results.get_search_page_header()).to_be_visible(timeout=4000)
    expect(search_results.is_products_present(product_name)).to_be_visible(timeout=4000)
@pytest.mark.sanity
def test_search_criteria(page):
    """
    Validate searching with different search criteria
    """
    home_page = HomePage(page)
    search_results = SearchResultsPage(page)
    product_name = Config.product_names

    home_page.enter_product_name(product_name="")
    home_page.click_search()
    page.wait_for_timeout(4000)
    not_ava_product = search_results.get_msg_no_product()
    expect(not_ava_product).to_contain_text("There is no product that matches the search criteria.", timeout=4000)

    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)
    expect(search_results.get_search_page_header()).to_be_visible(timeout=4000)
    expect(search_results.is_products_present(product_name)).to_be_visible(timeout=4000)














