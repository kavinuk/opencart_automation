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


