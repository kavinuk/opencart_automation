"""
Test Case: Add Product to Cart

===========================================
Manual Test Steps
===========================================

1. Open the application in the browser.
2. Locate the search box on the homepage.
3. Enter a valid product name (e.g., "iPhone") and click the Search button.
4. Verify that the search results page displays products matching the entered name.
5. Select the desired product from the list.
6. On the product page, update the product quantity (e.g., 2).
7. Click on the "Add to Cart" button.
8. Verify that a success confirmation message is displayed indicating
   the product has been successfully added to the cart.

Expected Result:
----------------
The product should be successfully added to the shopping cart,
and a visible confirmation message should appear.
"""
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


@pytest.mark.regression
def test_add_product_to_cart(page):
    # --- Test Data ---
    product_name = Config.product_name
    quantity = Config.product_quantity
    # --- Page Object Initialization ---
    home_page = HomePage(page)
    search_page = SearchResultsPage(page)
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

@pytest.mark.regression
@pytest.mark.sanity
def test_add_product_to_cart_from_wishlist(page):
    """
    Automated Test Case: Add Product to Cart from Wishlist
    This test case automates the process of logging in, navigating to the wishlist,
    and adding a product from the wishlist to the shopping cart.
    :param page:
    :return:
    """
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account = MyAccount(page)
    product_page = ProductPage(page)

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
    # --- Step 4: Navigate to Wishlist ---
    my_account.get_wish_list_link()
    # --- Step 5: Add Product from Wishlist to Cart ---
    my_account.add_cart_wishlist_product_to_cart(Config.product_name)
    # --- Step 3: Set Quantity and Add to Cart ---
    product_page.set_quantity(Config.product_quantity)
    page.wait_for_timeout(4000)
    product_page.add_to_cart()
    page.wait_for_timeout(6000)
    # --- Step 4: Verify Confirmation Message ---
    # Ensure the success message appears within 3 seconds after adding the product
    expect(product_page.get_confirmation_message()).to_be_visible(timeout=4000)


@pytest.mark.sanity
def test_add_product_to_cart_view_shopping_cart(page):
    """
    Automated Test Case: Add Product to Cart and View Shopping Cart
    This test case automates the process of searching for a product, adding it to the cart,
    and then viewing the shopping cart to verify the added product.
    :param page:
    :return:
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
    #click cart items to navigate to shopping cart page
    product_page.click_items_to_navigate_to_cart()
    page.wait_for_timeout(4000)
    product_page.click_view_cart()
    page.wait_for_timeout(4000)
    # --- Step 5: Verify Product in Shopping Cart ---
    expect(shopping_cart_page.get_product_name()).to_contain_text(product_name, timeout=4000)

@pytest.mark.sanity
def test_add_product_to_cart_view_shopping_cart_link_msg(page):
    """
    Automated Test Case: Add Product to Cart and View Shopping Cart via Link Message
    This test case automates the process of searching for a product, adding it to the cart,
    and then viewing the shopping cart using the link message to verify the added product.
    :param page:
    :return:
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
    expect(shopping_cart_page.get_product_name()).to_contain_text(product_name, timeout=4000)


@pytest.mark.sanity
def test_add_product_to_cart_home(page):
    """
    Automated Test Case: Add Product to Cart from Home Page
    This test case automates the process of searching for a product on the home page,
    adding it to the cart, and then viewing the shopping cart to verify the added product.
    :param page:
    :return:
    """
    # --- Test Data ---
    product_name1 = Config.product_name1

    # --- Page Object Initialization ---
    home_page = HomePage(page)
    shopping_cart_page = ShoppingCartPage(page)
    product_page = ProductPage(page)
    #click add to cart from home page
    home_page.click_add_to_cart_home(product_name1)
    page.wait_for_timeout(4000)
    #verify confirmation message and click shopping cart link message to navigate to shopping cart page
    expect(product_page.get_confirmation_message()).to_be_visible(timeout=4000)
    home_page.click_shopping_cart_link_msg_home()
    page.wait_for_timeout(4000)
    # --- Step 5: Verify Product in Shopping Cart ---
    expect(shopping_cart_page.get_product_name()).to_contain_text(product_name1, timeout=4000)
















