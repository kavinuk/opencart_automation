from playwright.sync_api import Page,sync_playwright
class HomePage:

    def __init__(self,page):
        #pages initalisation
        self.page = page
        #locators
        self.my_accounts_link = page.locator('span:has-text("My Account")')
        self.register_link = page.locator('a:has-text("Register")')
        self.login_link = page.locator('a:has-text("Login")')
        self.search_box = page.locator("input[placeholder='Search']")
        self.search_button = page.locator('#search button[type="button"]')
        self.logout_link = page.locator('li a:has-text("Logout")')
        self.wishlist_link = page.locator("span:has-text('Wish List')")
        self.product_name_check = page.locator("tbody td:nth-child(2)")
        self.product_name_display = page.locator("h4")
        self.cart_home_button = page.get_by_text("Add to Cart")
        self.shopping_cart_link_msg_home = page.locator('.alert a:nth-child(3)')
        self.check_out_home = page.locator('a[title="Checkout"]')

    def get_home_page_title(self):
        title = self.page.title()
        return title
    def click_my_account(self):
        try:
            self.my_accounts_link.click()
        except Exception as e:
            print(f"Exception while clicking 'my account' : {e}")
            raise
    def click_register(self):
        try:
            self.register_link.click()
        except Exception as e:
            print(f"Exception while clicking 'register' : {e}")
            raise
    def click_login(self):
        try:
            self.login_link.click()
        except Exception as e:
            print(f"Exception while clicking 'login' : {e}")
            raise
    def click_logout(self):
        try:
            self.logout_link.click()
        except Exception as e:
            print(f"Exception while clicking 'logout' : {e}")
            raise
    def click_wishlist(self):
        try:
            self.wishlist_link.click()
        except Exception as e:
            print(f"Exception while clicking 'wishlist' : {e}")
            raise

    def enter_product_name(self,product_name:str):
        try:
            self.search_box.fill(product_name)
        except Exception as e:
            print(f"Exception while entering product name '{product_name}' : {e}")
            raise
    def click_search(self):
        try:
            self.search_button.click()
        except Exception as e:
            print(f"Exception while clicking 'search' button : {e}")
            raise
    def click_add_to_cart_home(self,product_name1:str):
        try:
            for i in range(self.product_name_display.count()):
                name = self.product_name_display.nth(i).inner_text()
                if name == product_name1:
                    self.cart_home_button.nth(i).click()
                    break
        except Exception as e:
            print(f"Exception while clicking 'add to cart' for product '{product_name1}' : {e}")
            raise

    def click_shopping_cart_link_msg_home(self):
        try:
            self.shopping_cart_link_msg_home.click()
        except Exception as e:
            print(f"Exception while clicking 'shopping cart link message' on home page : {e}")
            raise

    def click_check_out_button(self):
        try:
            self.check_out_home.click()
        except Exception as e:
            print(f"Exception while clicking 'check out' button : {e}")
            raise
    def verify_check_out(self):
        try:
            return self.check_out_home
        except Exception as e:
            print(f"Exception while getting 'check out' button : {e}")
            raise