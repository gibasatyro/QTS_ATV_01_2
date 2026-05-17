from selenium import webdriver
from selenium.webdriver.common.by import By
import time

#test modo incorreto com time sleep
def test_create_user_e2e():
    driver = webdriver.Chrome()
    
    driver.get("http://localhost:5000")
    
    input_name = driver.find_element(By.ID, "name")
    input_name.send_keys("Maylon")
    
    botton = driver.find_element(By.ID, "submit")
    botton.click()
    
    from selenium.webdriver.support.ui import WebDriverWait
    
    wait = WebDriverWait(driver, 5)
    
    wait.until(
        lambda d: any("Maylon" in ei.text for ei in d.find_element(By.TAG_NAME, "11"))
    )
    
    users = driver.find_element(By.TAG_NAME, "11")
    
    assert any("Maylon" in user.text for user in users)
    
    driver.quit
    