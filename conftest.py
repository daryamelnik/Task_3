import pytest
import os
import glob
import subprocess
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

BASE_URL = "https://stellarburgers.education-services.ru/"

def get_chromedriver_path():
    base_path = ChromeDriverManager().install()
    base_dir = os.path.dirname(base_path)
    chromedriver_binary = os.path.join(base_dir, 'chromedriver')
    if os.path.exists(chromedriver_binary) and os.path.isfile(chromedriver_binary):
        return chromedriver_binary
    return base_path

def get_geckodriver_path():
    try:
        geckodriver_dir = os.path.expanduser("~/.wdm/drivers/geckodriver")
        if not os.path.exists(geckodriver_dir):
            os.makedirs(geckodriver_dir, exist_ok=True)
        
        geckodriver_path = os.path.join(geckodriver_dir, "geckodriver")
        
        if os.path.exists(geckodriver_path) and os.access(geckodriver_path, os.X_OK):
            return geckodriver_path
        
        import zipfile
        import urllib.request
        
        url = "https://github.com/mozilla/geckodriver/releases/download/v0.33.3/geckodriver-v0.33.3-macos.tar.gz"
        tar_path = os.path.join(geckodriver_dir, "geckodriver.tar.gz")
        
        if not os.path.exists(tar_path):
            print(f"Downloading GeckoDriver from {url}")
            urllib.request.urlretrieve(url, tar_path)
        
        import tarfile
        with tarfile.open(tar_path, "r:gz") as tar:
            tar.extractall(geckodriver_dir)
        
        os.chmod(geckodriver_path, 0o755)
        return geckodriver_path
    except Exception as e:
        print(f"Failed to setup GeckoDriver: {e}")
        return None

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="chrome or firefox")

@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    
    if browser == "firefox":
        geckodriver_path = get_geckodriver_path()
        if not geckodriver_path:
            pytest.skip("GeckoDriver not available")
        options = FirefoxOptions()
        driver = webdriver.Firefox(service=FirefoxService(geckodriver_path), options=options)
    else:
        options = ChromeOptions()
        options.add_argument("--disable-blink-features=AutomationControlled")
        chromedriver_path = get_chromedriver_path()
        driver = webdriver.Chrome(service=ChromeService(chromedriver_path), options=options)
    
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    yield driver
    driver.quit()

@pytest.fixture
def browser(driver):
    return driver