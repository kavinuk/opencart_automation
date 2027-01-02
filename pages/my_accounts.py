from playwright.sync_api import Playwright,Page
from pages.logout_page import LogoutPage
class MyAccount:
    def __init__(self,page):
        self.page = page
        #locators
        self.msg_heading = page.locator('h2:has-text("My Account")')
        self.link_logout = page.locator('.list-group-item:has-text("Logout")')
        self.wish_list_link = page.locator('a[id="wishlist-total"]')
        self.product_wishlist = page.locator('.table-responsive  tbody tr td:nth-child(2)')
        self.wish_list_cart = page.locator("td i[class='fa fa-shopping-cart']")
        self.my_account_dropdown = page.locator('a[title="My Account"]')
        self.my_account_option = page.locator('.dropdown-menu-right li:nth-child(1)')
        self.site_map = page.locator("footer a:has-text('Site Map')")
        self.my_account_site_map = page.locator("#content a:has-text('My Account')")
        self.right_col_order_history = page.locator(".list-group a:has-text('Order History')")
        self.right_col_my_account = page.locator(".list-group a:has-text('My Account')")
        self.breadcrumb_items = page.locator("ul.breadcrumb li")
        self.breadcrumb_home_link = page.locator("ul.breadcrumb li:nth-child(1) a")
        self.breadcrumb_account_link = page.locator("ul.breadcrumb li:nth-child(2) a")
        self.edit_account_info_link = page.locator("#content li a:has-text('Edit your account information')")
        self.my_account_info_heading = page.locator("h1:has-text('My Account Information')")
        self.right_col_edit_account = page.locator(".list-group a:has-text('Edit Account')")
        self.account_info_site_map = page.locator("a:has-text('Account Information')")
        self.first_name_account_info = page.locator("#input-firstname")
        self.last_name_account_info = page.locator("#input-lastname")
        self.email_account_info = page.locator("#input-email")
        self.telephone_account_info = page.locator("#input-telephone")
        self.continue_button_account_info = page.locator("input[value='Continue']")
        self.success_msg_account_info = page.locator(".alert.alert-success.alert-dismissible")
        self.login_dropdown = page.locator('.dropdown-menu a:has-text("Login")')

    def account_page_heading(self):

        try:
            return self.msg_heading
        except Exception as e:
            print(f"Error returning My Account page heading: {e}")
        return None

    def click_logout(self):
        try:
            self.link_logout.click()
            return LogoutPage(self.page)
        except Exception as e:
            print(f"Error trying to click Logout button: {e}")
            raise e

    def get_page_title(self):
        try:
            return self.page.title()
        except Exception as e:
            print(f"Error retrieving to get page title: {e}")

    def get_wish_list_link(self):
        try:
            self.wish_list_link.click()
        except Exception as e:
            print(f"Error while clicking wishlist link: {e}")
            raise e

    def add_cart_wishlist_product_to_cart(self,product_name:str):
        try:
            for i in range(self.product_wishlist.count()):
                name = self.product_wishlist.nth(i).inner_text()
                if name == product_name:
                    self.wish_list_cart.nth(i).click()
                    break
        except Exception as e:
            print(f"Error while adding wishlist product to cart: {e}")
            raise e

    def click_my_account_dropdown(self):
        try:
            self.my_account_dropdown.click()
        except Exception as e:
            print(f"Error while clicking My Account dropdown: {e}")
            raise e


    def get_my_account_option(self):
        try:
            return self.my_account_option
        except Exception as e:
            print(f"Error while getting My Account option: {e}")
            raise e

    def click_site_map(self):
        try:
            self.site_map.click()
        except Exception as e:
            print(f"Error while clicking Site Map link: {e}")
            raise e

    def click_my_account_site_map(self):
        try:
            self.my_account_site_map.click()
        except Exception as e:
            print(f"Error while clicking My Account link in Site Map: {e}")
            raise e

    def click_right_col_order_history(self):
        try:
            self.right_col_order_history.click()
        except Exception as e:
            print(f"Error while clicking Order History link in right column: {e}")
            raise e

    def click_right_col_my_account(self):
        try:
            self.right_col_my_account.click()
        except Exception as e:
            print(f"Error while clicking My Account link in right column: {e}")
            raise e

    def get_breadcrumb_items(self):
        try:
            return self.breadcrumb_items
        except Exception as e:
            print(f"Error while getting breadcrumb items: {e}")
            raise e
    def get_breadcrumb_home_link(self):
        try:
            return self.breadcrumb_home_link
        except Exception as e:
            print(f"Error while getting breadcrumb home link: {e}")
            raise e
    def get_breadcrumb_account_link(self):
        try:
            return self.breadcrumb_account_link
        except Exception as e:
            print(f"Error while getting breadcrumb account link: {e}")
            raise e

    def click_my_account_option_dropdown(self):
        try:
            self.my_account_option.click()
        except Exception as e:
            print(f"Error while clicking My Account option in dropdown: {e}")
            raise e

    def click_edit_account_info_link(self):
        try:
            self.edit_account_info_link.click()
        except Exception as e:
            print(f"Error while clicking Edit Account Info link: {e}")
            raise e

    def get_my_account_info_heading(self):
        try:
            return self.my_account_info_heading
        except Exception as e:
            print(f"Error while getting My Account Information heading: {e}")
            raise e

    def click_right_col_edit_account(self):
        try:
            self.right_col_edit_account.click()
        except Exception as e:
            print(f"Error while clicking Edit Account link in right column: {e}")
            raise e

    def click_my_account_info_site_map(self):
        try:
            self.account_info_site_map.click()
        except Exception as e:
            print(f"Error while clicking Account Information link in Site Map: {e}")
            raise e

    def set_first_name(self, first_name: str):
        try:
            self.first_name_account_info.fill(first_name)
        except Exception as e:
            print(f"Error while setting first name: {e}")
            raise e

    def set_last_name(self, last_name: str):
        try:
            self.last_name_account_info.fill(last_name)
        except Exception as e:
            print(f"Error while setting last name: {e}")
            raise e

    def set_email(self, email: str):
        try:
            self.email_account_info.fill(email)
        except Exception as e:
            print(f"Error while setting email: {e}")
            raise e

    def set_telephone(self, telephone: str):
        try:
            self.telephone_account_info.fill(telephone)
        except Exception as e:
            print(f"Error while setting telephone: {e}")
            raise e

    def click_continue_button(self):
        try:
            self.continue_button_account_info.click()
        except Exception as e:
            print(f"Error while clicking Continue button: {e}")
            raise e

    def get_success_msg_account_info(self):
        try:
            return self.success_msg_account_info
        except Exception as e:
            print(f"Error while getting success message after updating account info: {e}")
            raise e

    def click_login_dropdown(self):
        try:
            self.login_dropdown.click()
        except Exception as e:
            print(f"Error while clicking Login dropdown: {e}")
            raise e