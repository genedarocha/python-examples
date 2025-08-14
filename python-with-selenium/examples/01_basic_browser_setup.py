"""
01_basic_browser_setup.py
Basic example: Setting up a browser and navigating to a website.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def basic_browser_setup():
    """Sets up Chrome browser and navigates to Google."""
    # Set up Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        # Navigate to Google
        driver.get("https://www.google.com")
        print(f"Page title: {driver.title}")
        print(f"Current URL: {driver.current_url}")
        
    finally:
        # Always close the browser
        driver.quit()

if __name__ == "__main__":
    basic_browser_setup()
