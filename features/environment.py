import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime

# Carpeta para screenshots
SCREENSHOT_DIR = "reports/screenshots"
if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

def before_all(context):
    """Se ejecuta una vez antes de todos los tests"""
    # Configuración de Logging (opcional, si usas el logger de la clase 13)
    # context.config.setup_logging()
    pass

def before_scenario(context, scenario):
    """Se ejecuta antes de cada escenario: Abre el navegador"""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless") 
    
    # Inicializamos el driver y lo guardamos en el contexto global
    context.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    context.driver.implicitly_wait(5)

def after_step(context, step):
    """Se ejecuta después de cada paso: Captura foto si falla"""
    if step.status == "failed":
        timestamp = datetime.now().strftime("%H-%M-%S")
        filename = f"{step.name[:10]}_{timestamp}.png".replace(" ", "_")
        filepath = os.path.join(SCREENSHOT_DIR, filename)
        
        context.driver.save_screenshot(filepath)
        print(f"📸 Screenshot guardado en: {filepath}")

def after_scenario(context, scenario):
    """Se ejecuta al final de cada escenario: Cierra navegador"""
    if hasattr(context, 'driver'):
        context.driver.quit()