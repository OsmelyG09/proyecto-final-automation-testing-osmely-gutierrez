import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_reader import load_csv_data
from utils.logger import get_logger

logger = get_logger("TestShopping")
checkout_cases = load_csv_data("data/checkout_data.csv")

def test_agregar_y_verificar_producto_en_carrito(driver):
    """
    Verifica añadir un producto al carrito, el incremento del badge y su presencia en el detalle.
    """
    logger.info("Ejecutando test: agregar y verificar producto en carrito")
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_count() == "1"

    inventory_page.go_to_cart()
    cart_page = CartPage(driver)
    item_name = cart_page.get_first_item_name()
    logger.info(f"Producto verificado en carrito: {item_name}")
    assert item_name == "Sauce Labs Backpack"

def test_eliminar_producto_del_carrito(driver):
    """
    Verifica que al quitar un producto desde el catálogo el contador del carrito vuelva a 0.
    """
    logger.info("Ejecutando test: eliminar producto del carrito")
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_count() == "1"

    inventory_page.remove_backpack_from_cart()
    logger.info("Producto removido del catálogo")
    assert inventory_page.get_cart_count() == "0"

@pytest.mark.parametrize("customer", checkout_cases, ids=[c["first_name"] for c in checkout_cases])
def test_checkout_completo_e2e(driver, customer):
    """
    Flujo E2E completo: Login -> Agregar producto -> Carrito -> Checkout con datos CSV -> Confirmación.
    """
    logger.info(f"Iniciando compra E2E para cliente: {customer['first_name']} {customer['last_name']}")
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_info(
        customer["first_name"],
        customer["last_name"],
        customer["postal_code"]
    )
    checkout_page.finish_checkout()

    confirmation = checkout_page.get_confirmation_message()
    logger.info(f"Compra confirmada con mensaje: {confirmation}")
    assert confirmation == "Thank you for your order!"