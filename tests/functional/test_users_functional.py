import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from app.services import user_service

@pytest.fixture(autouse=True)
def clean_storage_before_e2e():
    user_service.users.clear()
    user_service.current_id = 1
    yield

def test_create_user_e2e_wait():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost:5000")

        input_name = driver.find_element(By.ID, "name")
        input_name.send_keys("Maylon")

        driver.find_element(By.ID, "submit").click()

        wait = WebDriverWait(driver, 5)
        wait.until(
            lambda d: any(
                "Maylon" in el.text for el in d.find_elements(By.TAG_NAME, "li")
            )
        )

        users = driver.find_elements(By.TAG_NAME, "li")
        assert any("Maylon" in user.text for user in users)

    finally:
        driver.quit()

def test_create_multiple_users_e2e_wait():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost:5000")

        input_name = driver.find_element(By.ID, "name")
        submit_button = driver.find_element(By.ID, "submit")

        input_name.send_keys("Gilberto Satyro")
        submit_button.click()

        wait = WebDriverWait(driver, 5)
        wait.until(
            lambda d: any(
                "Gilberto Satyro" in el.text
                for el in d.find_elements(By.TAG_NAME, "li")
            )
        )

        input_name.send_keys("Maylon Oliveira")
        submit_button.click()

        wait.until(
            lambda d: any(
                "Maylon Oliveira" in el.text
                for el in d.find_elements(By.TAG_NAME, "li")
            )
        )

        users = driver.find_elements(By.TAG_NAME, "li")
        user_texts = [user.text for user in users]

        assert any("Gilberto Satyro" in text for text in user_texts)
        assert any("Maylon Oliveira" in text for text in user_texts)

    finally:
        driver.quit()
        
        