import time

import pytest
from playwright.sync_api import expect
from pages.search_results_page import SearchResultsPage
from config import Config
from pages.my_accounts import MyAccount
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.shopping_cart_page import ShoppingCartPage
from pages.check_out_page import CheckOutPage

@pytest.mark.sanity
def test_place_order(page):
    """
    Automated Test Case: Place Order
    This test case automates the process of placing an order for a product.
    It includes searching for a product, adding it to the cart, proceeding to checkout,
    and completing the order placement.
    """
    # --- Test Data ---
    product_name = Config.product_name
    quantity = Config.product_quantity
    # --- Page Object Initialization ---
    home_page = HomePage(page)
    search_page = SearchResultsPage(page)
    shopping_cart_page = ShoppingCartPage(page)
    # --- Step 1: Search for a Product ---
    home_page.enter_product_name(product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)
    # --- Step 2: Select the Product from Search Results ---
    product_page = search_page.select_product(product_name)
    # --- Step 3: Set Quantity and Add to Cart ---
    product_page.set_quantity(quantity)
    product_page.add_to_cart()
    page.wait_for_timeout(4000)
    # --- Step 4: Verify Confirmation Message ---
    # Ensure the success message appears within 3 seconds after adding the product
    expect(product_page.get_confirmation_message()).to_be_visible(timeout=4000)
    #click shopping cart link message to navigate to shopping cart page
    product_page.click_shopping_cart_link_msg()
    page.wait_for_timeout(4000)
    # --- Step 5: Verify Product in Shopping Cart ---
    expect(shopping_cart_page.get_product_name()).to_contain_text(product_name)
    expect(shopping_cart_page.get_total_price()).to_be_visible(timeout=4000)
    expect(shopping_cart_page.get_total_price()).to_contain_text(Config.total_price)
    #checkout from shopping cart page
    expect(shopping_cart_page.view_checkout_button()).to_be_visible(timeout=4000)
    checkout_page = shopping_cart_page.click_on_checkout()
    page.wait_for_timeout(4000)
    expect(checkout_page.get_checkout_page_title()).to_contain_text("Checkout", timeout=4000)
    checkout_page.choose_checkout_option(Config.checkout_option)
    checkout_page.click_continue_guest()
    #--fill in billing details
    checkout_page.set_first_name(Config.first_name)
    checkout_page.set_last_name(Config.last_name)
    checkout_page.set_email(Config.email)
    checkout_page.set_telephone(Config.telephone_number)
    checkout_page.set_address1(Config.address1)
    checkout_page.set_address2(Config.address2)
    checkout_page.set_city(Config.city)
    checkout_page.set_pin(Config.postal_code)
    checkout_page.set_country(Config.country)
    checkout_page.set_state(Config.state)
    checkout_page.click_continue_after_billing_address()
    #checkout_page.click_continue_after_delivery_address()
    checkout_page.set_delivery_method(Config.delivery_method)
    checkout_page.click_continue_after_shipping_address()
    checkout_page.select_terms_and_conditions()
    checkout_page.click_continue_payment_method()
    expect(checkout_page.get_total_price_before_confirm()).to_contain_text(Config.totals, timeout=4000)
    checkout_page.click_confirm_order()
    expect(checkout_page.is_order_placed()).to_contain_text("Your order has been placed!", timeout=4000)
    page.wait_for_timeout(4000)
@pytest.mark.sanity
def test_checkout_page_title(page):
    """
    Automated Test Case: Verify Checkout Page Title
    This test case verifies that the title of the checkout page is displayed correctly.
    """
    # --- Page Object Initialization ---
    home_page = HomePage(page)
    search_page = SearchResultsPage(page)
    shopping_cart_page = ShoppingCartPage(page)
    checkout_page = CheckOutPage(page)

    # --- Step 1: Search for a Product ---
    home_page.enter_product_name(Config.product_name)
    home_page.click_search()
    page.wait_for_timeout(4000)

    # --- Step 2: Select the Product from Search Results ---
    product_page = search_page.select_product(Config.product_name)

    # --- Step 3: Set Quantity and Add to Cart ---
    product_page.set_quantity(Config.product_quantity)
    product_page.add_to_cart()
    page.wait_for_timeout(4000)

    # --- Step 4: Verify Confirmation Message ---
    expect(product_page.get_confirmation_message()).to_be_visible(timeout=4000)

    # --- Step 5: Navigate to Shopping Cart ---
    product_page.click_shopping_cart_link_msg()
    page.wait_for_timeout(4000)

    # --- Step 6: Proceed to Checkout ---
    expect(shopping_cart_page.view_checkout_button()).to_be_visible(timeout=4000)
    checkout_page = shopping_cart_page.click_on_checkout()
    page.wait_for_timeout(4000)

    # --- Step 7: Verify Checkout Page Title ---
    expect(checkout_page.get_checkout_page_title()).to_contain_text("Checkout", timeout=4000)

@pytest.mark.sanity
def test_checkout_page_from_home_page(page):
    """
    Automated test case : verify the checkout from home page
    :param page:
    :return:
    """
    # --- Page Object Initialization ---
    home_page = HomePage(page)
    checkout_page = CheckOutPage(page)
    # ---step1 click checkout in home page
    expect(home_page.verify_check_out()).to_be_visible(timeout=4000)
    home_page.click_check_out_button()
    page.wait_for_timeout(4000)
    # ---step2 verify checkout page
    expect(checkout_page.get_checkout_page_title()).to_contain_text("Shopping Cart", timeout=4000)
