import os
from datetime import datetime
import pytest
import pytest_html
from selenium import webdriver
from utils.logger import get_logger

logger = get_logger("Conftest")

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # Desactiva popups de guardado de contraseñas de Chrome que suelen molestar en SauceDemo
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })

    # Si se ejecuta en CI (GitHub Actions), activa modo headless automáticamente
    if os.getenv("CI") == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    logger.info("Iniciando instancia de Chrome WebDriver")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)

    yield browser

    logger.info("Cerrando instancia de Chrome WebDriver")
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook de Pytest que captura screenshot automáticamente si un test de UI falla
    y lo adjunta al reporte HTML generado por pytest-html.
    """
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver", None)
        if browser:
            os.makedirs("screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            # Limpia caracteres especiales del nombre del test (útil en tests parametrizados)
            clean_name = item.name.replace("[", "_").replace("]", "").replace("/", "_")
            file_path = os.path.join("screenshots", f"{clean_name}_{timestamp}.png")

            browser.save_screenshot(file_path)
            logger.error(f"Test fallido: '{item.name}'. Captura guardada en: {file_path}")

            # Incrusta la imagen en el reporte HTML usando ruta relativa desde reports/
            rel_path = os.path.join("..", file_path)
            extras.append(pytest_html.extras.image(rel_path))

    report.extras = extras