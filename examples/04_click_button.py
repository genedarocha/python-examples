"""
04_click_button.py
Basic example: Clicking a button on a webpage.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def click_button():
    """Clicks the Google Search button."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://www.google.com")
        
        # Type in search box
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Selenium WebDriver")
        
        # Find and click the search button
        search_button = driver.find_element(By.NAME, "btnK")
        search_button.click()
        
        time.sleep(2)
        print(f"Clicked search button. Page title: {driver.title}")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    click_button() 