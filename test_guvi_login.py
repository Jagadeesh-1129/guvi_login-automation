import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def setup():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

def test_login_page_url(setup):
    driver = setup
    driver.get("https://www.guvi.in/")
    
    # Click login button
    driver.find_element(By.LINK_TEXT, "Login").click()
    
    assert driver.current_url == "https://www.guvi.in/sign-in/"

def test_login_fields_visible(setup):
    driver = setup
    driver.get("https://www.guvi.in/sign-in/")
    
    # Username field
    username = driver.find_element(By.ID, "email")
    assert username.is_displayed() and username.is_enabled()
    
    # Password field
    password = driver.find_element(By.ID, "password")
    assert password.is_displayed() and password.is_enabled()

def test_submit_button(setup):
    driver = setup
    driver.get("https://www.guvi.in/sign-in/")
    
   
    driver.find_element(By.ID, "email").send_keys("wronguser@gmail.com")
    driver.find_element(By.ID, "password").send_keys("wrongpass123")
    
   
    login_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
    assert login_btn.is_displayed() and login_btn.is_enabled()
    login_btn.click()
    
    assert "sign-in" in driver.current_url
