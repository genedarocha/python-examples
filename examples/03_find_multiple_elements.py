"""
03_find_multiple_elements.py
Basic example: Finding multiple elements on a page.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def find_multiple_elements():
    """Finds multiple search result links on Google."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://www.google.com")
        
        # Perform a search
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Python programming")
        search_box.submit()
        
        time.sleep(3)  # Wait for results
        
        # Find all search result links
        result_links = driver.find_elements(By.CSS_SELECTOR, "h3")
        
        print(f"Found {len(result_links)} search results:")
        for i, link in enumerate(result_links[:5], 1):  # Show first 5
            print(f"{i}. {link.text}")
            
    finally:
        driver.quit()

if __name__ == "__main__":
    find_multiple_elements() 