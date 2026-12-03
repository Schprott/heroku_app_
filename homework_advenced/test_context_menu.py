import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


def test_context_menu(driver):
    driver.get('https://the-internet.herokuapp.com/context_menu')
    actions = ActionChains(driver)
    hotspot = driver.find_element(By.XPATH, '//div[@id="hot-spot"]')
    actions.context_click(hotspot).perform()
    alert = driver.switch_to.alert
    assert alert.text == 'You selected a context menu'
    time.sleep(2)
    alert.accept()