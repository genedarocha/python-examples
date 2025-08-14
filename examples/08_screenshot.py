"""
08_screenshot.py
Intermediate example: Taking screenshots with Selenium.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

def take_screenshot():
    """Takes screenshots of web pages."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        # Create screenshots directory
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")
        
        # Navigate to Google
        driver.get("https://www.google.com")
        
        # Take full page screenshot
        driver.save_screenshot("screenshots/google_homepage.png")
        print("Screenshot saved: google_homepage.png")
        
        # Perform search
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Python Selenium")
        search_box.submit()
        
        time.sleep(3)  # Wait for results
        
        # Take screenshot of search results
        driver.save_screenshot("screenshots/search_results.png")
        print("Screenshot saved: search_results.png")
        
        # Take screenshot of specific element
        results_div = driver.find_element(By.ID, "search")
        results_div.screenshot("screenshots/results_element.png")
        print("Element screenshot saved: results_element.png")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    take_screenshot() 