"""
03_explicit_waits.py
Intermediate example: Using explicit waits for reliable automation.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def explicit_waits_demo():
    """Demonstrates explicit waits and expected conditions."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://www.google.com")
        
        # Wait for search box to be clickable
        wait = WebDriverWait(driver, 10)
        search_box = wait.until(EC.element_to_be_clickable((By.NAME, "q")))
        
        search_box.send_keys("Selenium WebDriver")
        search_box.submit()
        
        # Wait for search results to load
        results = wait.until(EC.presence_of_element_located((By.ID, "search")))
        print("Search results loaded successfully!")
        
        # Wait for first result to be visible
        first_result = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h3")))
        print(f"First result: {first_result.text}")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    explicit_waits_demo()
