from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest


@pytest.fixture
def driver():
    driver = webdriver.Chrome()

    options = Options()
    options.add_argument("--disable-popup-blocking")
    options.add_argument('--start-maximized')
    options.add_argument('--disable-notifications')

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()