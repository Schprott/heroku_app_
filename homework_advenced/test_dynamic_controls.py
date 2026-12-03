import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_controls(driver):
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")
    driver.find_element(By.XPATH, "//button[text() = 'Remove']").click()
    wait = WebDriverWait(driver, 10)
    message = wait.until(EC.visibility_of_element_located((By.ID, "message")))
    assert message.text == "It's gone!"

    checkbox = wait.until(EC.invisibility_of_element_located((By.ID, "checkbox")))
    element_disabled = driver.find_element(By.XPATH, "//input[@type='text']")
    assert not element_disabled.is_enabled()

    driver.find_element(By.XPATH, "//button[text() = 'Enable']").click()
    message = wait.until(EC.visibility_of_element_located((By.ID, "message")))
    assert message.text == "It's enabled!"

    element_disabled = driver.find_element(By.XPATH, "//input[@type='text']")
    assert element_disabled.is_enabled()
