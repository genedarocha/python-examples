"""
02_find_element.py
Basic example: Finding elements and performing basic interactions.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def find_element_demo():
    """Demonstrates finding elements and basic interactions."""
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
        
        # Find multiple elements
        results = driver.find_elements(By.CSS_SELECTOR, "h3")
        print(f"Found {len(results)} search results")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    find_element_demo()
