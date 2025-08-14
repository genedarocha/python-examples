"""
05_form_filling.py
Basic example: Filling out a simple form.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def form_filling():
    """Demonstrates form filling using a test form."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        # Navigate to a test form (using httpbin for demo)
        driver.get("https://httpbin.org/forms/post")
        
        # Fill out form fields
        customer_name = driver.find_element(By.NAME, "custname")
        customer_name.send_keys("John Doe")
        
        customer_tel = driver.find_element(By.NAME, "custtel")
        customer_tel.send_keys("555-1234")
        
        customer_email = driver.find_element(By.NAME, "custemail")
        customer_email.send_keys("john@example.com")
        
        # Select pizza size (radio button)
        size_large = driver.find_element(By.XPATH, "//input[@value='large']")
        size_large.click()
        
        print("Form filled successfully!")
        time.sleep(2)
        
    finally:
        driver.quit()

if __name__ == "__main__":
    form_filling() 