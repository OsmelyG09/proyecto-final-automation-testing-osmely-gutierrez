import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.data_reader import load_json_data
from utils.logger import get_logger

logger = get_logger("TestLogin")
login_cases = load_json_data("data/login_data.json")

@pytest.mark.parametrize("case", login_cases, ids=[c["username"] for c in login_cases])
def test_login_parametrizado(driver, case):
    """
    Valida escenarios positivos y negativos de inicio de sesión leyendo datos desde JSON.
    """
    logger.info(f"Iniciando prueba de login para usuario: {case['username']}")
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(case["username"], case["password"])

    if case["expected_result"] == "success":
        inventory_page = InventoryPage(driver)
        title = inventory_page.get_title()
        logger.info(f"Login exitoso. Título obtenido: {title}")
        assert title.upper() == case["expected_detail"]
    else:
        error_msg = login_page.get_error_message()
        logger.info(f"Login rechazado correctamente. Mensaje: {error_msg}")
        assert case["expected_detail"] in error_msg