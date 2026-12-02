# Framework de Automatización de Pruebas (UI + API) - SauceDemo & JSONPlaceholder

## 1. Propósito del Proyecto
Framework integral de automatización de pruebas desarrollado en Python como Trabajo Final Integrador. Su objetivo es validar de forma automatizada, independiente y reproducible tanto los flujos funcionales críticos de interfaz web en **SauceDemo** (`https://www.saucedemo.com/`) como los endpoints REST de **JSONPlaceholder** (`https://jsonplaceholder.typicode.com/`), aplicando el patrón de diseño **Page Object Model (POM)**, ejecución dirigida por datos (*Data-Driven Testing*), registro de logs y generación de reportes HTML con captura automática de evidencias ante fallos.

---

## 2. Tecnologías Utilizadas
* **Lenguaje:** Python 3.10+
* **Framework de Testing:** Pytest
* **Automatización Web (UI):** Selenium WebDriver
* **Automatización de API:** Requests
* **Reportes Visuales:** Pytest-HTML (`--self-contained-html`)
* **Logging:** Módulo estándar `logging` de Python
* **Control de Versiones & CI/CD:** Git, GitHub y GitHub Actions

---

## 3. Estructura del Proyecto

```text
proyecto-final-automation-testing-osmely-gutierrez/
├── .github/
│   └── workflows/
│       └── tests.yml                # Pipeline CI/CD en GitHub Actions
├── data/
│   ├── checkout_data.csv            # Datos externos para pruebas de checkout
│   └── login_data.json              # Casos positivos y negativos de autenticación
├── logs/
│   └── ejecucion.log                # Registro detallado de pasos de ejecución
├── pages/
│   ├── base_page.py                 # Clase base con métodos y esperas explícitas
│   ├── login_page.py                # Page Object de inicio de sesión
│   ├── inventory_page.py            # Page Object del catálogo de productos
│   ├── cart_page.py                 # Page Object del carrito de compras
│   └── checkout_page.py             # Page Object del proceso de compra E2E
├── reports/
│   └── reporte.html                 # Reporte visual generado tras la ejecución
├── screenshots/                     # Capturas automáticas en caso de fallo (PNG)
├── tests/
│   ├── api/
│   │   └── test_jsonplaceholder_api.py  # Pruebas GET, POST, DELETE y encadenamiento
│   └── ui/
│       ├── test_login.py            # Pruebas parametrizadas de login
│       └── test_shopping_flow.py    # Pruebas E2E de carrito y checkout
├── utils/
│   ├── data_reader.py               # Lectura de archivos JSON y CSV
│   └── logger.py                    # Configuración centralizada de logs
├── .gitignore
├── conftest.py                      # Fixtures de WebDriver y hook de screenshots
├── pytest.ini                       # Configuración global de Pytest
├── requirements.txt                 # Dependencias del proyecto
└── README.md
```

## 4. Instalación y Ejecución

### Requisitos previos
* Python 3.10+
* Google Chrome instalado
* Git

### Instalación
```bash
git clone https://github.com/OsmelyG09/proyecto-final-automation-testing-osmely-gutierrez.git
cd proyecto-final-automation-testing-osmely-gutierrez
python3 -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Ejecución de las pruebas
```bash
pytest                  # Suite completa (UI + API)
pytest tests/ui         # Solo pruebas de interfaz
pytest tests/api        # Solo pruebas de API
pytest -v               # Salida detallada
```

### Resultados generados
* **Reporte HTML:** `reports/reporte.html` (autocontenido, se abre en cualquier navegador).
* **Logs:** `logs/ejecucion.log`.
* **Capturas ante fallo:** carpeta `screenshots/`.

### Integración continua
Cada `push` a la rama `main` ejecuta el pipeline de GitHub Actions
(`.github/workflows/tests.yml`) y publica el reporte como artefacto `reporte-ejecucion-qa`.