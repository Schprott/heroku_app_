from pathlib import Path
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_file_upload(driver):
    driver.get("https://the-internet.herokuapp.com/upload")
    file_path = Path("testing_file.txt").resolve()
    driver.find_element(By.ID, "file-upload").send_keys(str(file_path))

    driver.find_element(By.ID, "file-submit").click()

    uploaded = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "uploaded-files")))
    assert uploaded.text == file_path.name