import time
import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.search_results_page import SearchResultsPage
from config import Config

@pytest.mark.sanity
@pytest.mark.regression
def test_product_display(page):
    """
    Automated Test Case: Product Display Verification
    This test case automates the process of searching for a product and verifying its display on the product page.
    :param page:
    :return:
    """
    # --- Test Data ---
    product_name = Config.product_name1
    # --- Page Object Initialization ---
    home_page = HomePage(page)
    search_page = SearchResultsPage(page)
    product_page = ProductPage(page)

    # --- Step 1: Search for a Product ---
    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)

    # --- Step 2: Select the Product from Search Results ---
    search_page.select_product(product_name)

    # --- Step 3: Verify Product Display on Product Page ---
    expect(product_page.get_product_visible_name()).to_contain_text(product_name, timeout=4000)
    expect(product_page.get_product_visible_name()).to_be_visible(timeout=4000)
    expect(product_page.get_product_visible_code()).to_contain_text(Config.product_code, timeout=4000)
    expect(product_page.get_product_visible_brand()).to_contain_text(Config.product_brand, timeout=4000)
    expect(product_page.get_product_visible_code()).to_be_visible(timeout=4000)
    expect(product_page.get_product_visible_brand()).to_be_visible(timeout=4000)

@pytest.mark.sanity
def test_product_display_stock(page):
    """
    Automated Test Case: Product Stock Display Verification
    This test case automates the process of searching for a product and verifying its stock status on the product page.
    :param page:
    :return:
    """
    # --- Test Data ---
    product_name = Config.product_name1
    # --- Page Object Initialization ---
    home_page = HomePage(page)
    search_page = SearchResultsPage(page)
    product_page = ProductPage(page)

    # --- Step 1: Search for a Product ---
    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)

    # --- Step 2: Select the Product from Search Results ---
    search_page.select_product(product_name)

    # --- Step 3: Verify Product Stock Status on Product Page ---
    expect(product_page.get_product_visible_stock_status()).to_be_visible(timeout=4000)
    expect(product_page.get_product_visible_stock_status()).to_contain_text(Config.available_stock_status, timeout=4000)
@pytest.mark.sanity
def test_product_display_price(page):
    """
    Automated Test Case: Product Price Display Verification
    This test case automates the process of searching for a product and verifying its price display on the product page.
    :param page:
    :return:
    """
    # --- Test Data ---
    product_name = Config.product_name1
    # --- Page Object Initialization ---
    home_page = HomePage(page)
    search_page = SearchResultsPage(page)
    product_page = ProductPage(page)

    # --- Step 1: Search for a Product ---fff
    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)

    # --- Step 2: Select the Product from Search Results ---
    search_page.select_product(product_name)

    # --- Step 3: Verify Product Price Display on Product Page ---
    expect(product_page.get_product_visible_price_with_tax()).to_contain_text(Config.price, timeout=4000)
    expect(product_page.get_product_visible_price_without_tax()).to_contain_text(Config.ex_price, timeout=4000)
    expect(product_page.get_product_visible_price_with_tax()).to_be_visible(timeout=4000)
    expect(product_page.get_product_visible_price_without_tax()).to_be_visible(timeout=4000)