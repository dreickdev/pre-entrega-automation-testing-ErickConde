# Framework de Automatización Integral - Proyecto Final

Este repositorio contiene un **Framework de Automatización de Pruebas** desarrollado en Python, que integra pruebas de Interfaz de Usuario (UI), de Servicios (API), y escenarios de negocio (BDD).

El objetivo es garantizar la Calidad Continua (Continuous Quality) de las plataformas web y móvil.

---

## ⚙️ Tecnologías y Estructura

### Tecnologías Utilizadas
* **Lenguaje:** Python 3.11+
* **Framework de Testing:** Pytest
* **Automatización UI:** Selenium WebDriver (Modo Headless en CI)
* **Pruebas de API:** Biblioteca Requests
* **BDD:** Behave (Gherkin)
* **Integración Continua:** GitHub Actions

### Estructura del Proyecto (Page Object Model)
El código está organizado siguiendo el patrón **Page Object Model (POM)**:
* `pages/`: Clases Page Object para la interacción UI.
* `tests/`: Tests de UI principales.
* `tests_api/`: Tests de servicios (endpoints GET, POST, DELETE).
* `features/`: Archivos Gherkin (.feature) para BDD.
* `.github/workflows/`: Contiene el pipeline de CI/CD (`ci_pipeline.yml`).

---

## 🏁 Instalación y Ejecución Local

### Pre-requisitos
1.  Tener Python 3.11 o superior instalado.
2.  Tener Git instalado.

### Instalación
1.  Clonar el repositorio:
    ```bash
    git clone [ENLACE DE TU REPOSITORIO AQUÍ]
    ```
2.  Instalar todas las dependencias (se requiere la librería behave, pytest, selenium, etc.):
    ```bash
    pip install -r requirements.txt
    ```

### Ejecución de Pruebas (Comandos Clave)
| Tipo de Prueba | Comando |
| :--- | :--- |
| **Suite Completa (UI, API, BDD)** | `pytest -v --html=reports/reporte_pytest.html --self-contained-html` |
| **BDD (Behave)** | `behave -f html -o reports/reporte_bdd.html features/` |
| **Tests Smoke (Pytest)** | `pytest -m smoke` |
| **Tests por Tag (Ejemplo)** | `pytest -m regression` |

---

## 📊 Observabilidad y Calidad Continua (CI/CD)

### Generación de Reportes
* **Reportes HTML:** Pytest y Behave generan reportes HTML detallados en la carpeta `reports/`. El argumento `--self-contained-html` asegura que las capturas de pantalla se incluyan.
* **Logging:** Se utiliza el módulo `logging` de Python para registrar los pasos clave de cada prueba.

### Pipeline de Integración Continua (CI/CD)
* El archivo `.github/workflows/ci_pipeline.yml` se ejecuta automáticamente en cada push o Pull Request.
* El pipeline ejecuta la suite completa y sube los reportes y logs generados como **Artifacts** para su descarga y revisión.
