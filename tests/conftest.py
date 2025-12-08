import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pytest_html import extras 


SCREENSHOT_DIR = "reports/screenshots"
if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

@pytest.fixture(scope="function")
def driver(request):
    """Fixture que inicia Chrome"""
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")

    
   #driver = webdriver.Chrome(service=service, options=options)
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    
    yield driver
    
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
    
        driver = item.funcargs.get('driver')
        
        if driver:
            timestamp = datetime.now().strftime("%H-%M-%S")
            file_name = f"{item.name}_{timestamp}.png"
            screenshot_path = os.path.join(SCREENSHOT_DIR, file_name)
            
            driver.save_screenshot(screenshot_path)
            

            if hasattr(rep, "extras"):
                rep.extras.append(extras.image(f"screenshots/{file_name}"))
            else:
                rep.extras = [extras.image(f"screenshots/{file_name}")]