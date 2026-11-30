from selenium.webdriver.common.by import By
from pages.base_page import BasePage

# Catálogo y carrito
class InventoryPage(BasePage):
    PRODUCTS_TITLE = (By.CLASS_NAME, "title")
    ADD_BACKPACK_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    REMOVE_BACKPACK_BTN = (By.ID, "remove-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    def get_title(self):
        return self.get_text(self.PRODUCTS_TITLE)

    def add_backpack_to_cart(self):
        self.click(self.ADD_BACKPACK_BTN)

    def remove_backpack_from_cart(self):
        self.click(self.REMOVE_BACKPACK_BTN)

    def get_cart_count(self):
        if self.is_visible(self.CART_BADGE):
            return self.get_text(self.CART_BADGE)
        return "0"

    def go_to_cart(self):
        self.click(self.CART_LINK)