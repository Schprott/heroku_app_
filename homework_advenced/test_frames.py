import time
import pytest
from selenium.webdriver.common.by import By


def test_frames(driver):
    driver.get("https://the-internet.herokuapp.com/frames")

    driver.find_element(By.XPATH, "//a[text()='iFrame']").click()
    iframe = driver.find_element(By.ID, "mce_0_ifr")

    driver.switch_to.frame(iframe)
    text = driver.find_element(By.ID, "tinymce")
    assert text.text == "Your content goes here."

    driver.switch_to.default_content()