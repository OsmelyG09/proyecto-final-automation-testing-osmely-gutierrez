from selenium.webdriver.common.by import By
from pages.base_page import BasePage

# Para completar flujos E2E.
class CartPage(BasePage):
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_first_item_name(self):
        return self.get_text(self.ITEM_NAME)

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)