"""
02_find_element_by_id.py
Basic example: Finding an element by ID and interacting with it.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def find_element_by_id():
    """Finds Google search box by ID and performs a search."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://www.google.com")
        
        # Find search box by name attribute
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Selenium Python")
        search_box.submit()
        
        time.sleep(2)  # Wait for results to load
        print(f"Search results page title: {driver.title}")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    find_element_by_id() 