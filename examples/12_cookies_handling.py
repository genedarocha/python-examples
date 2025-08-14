"""
12_cookies_handling.py
Intermediate example: Handling cookies with Selenium.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def cookies_handling():
    """Demonstrates cookie management with Selenium."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://www.google.com")
        
        # Get all cookies
        cookies = driver.get_cookies()
        print(f"Initial cookies count: {len(cookies)}")
        
        # Add a custom cookie
        driver.add_cookie({
            'name': 'test_cookie',
            'value': 'selenium_test',
            'domain': '.google.com'
        })
        
        # Get specific cookie
        test_cookie = driver.get_cookie('test_cookie')
        print(f"Added cookie: {test_cookie}")
        
        # Get all cookies again
        all_cookies = driver.get_cookies()
        print(f"Total cookies after adding: {len(all_cookies)}")
        
        # Delete specific cookie
        driver.delete_cookie('test_cookie')
        print("Deleted test_cookie")
        
        # Verify deletion
        deleted_cookie = driver.get_cookie('test_cookie')
        print(f"Cookie after deletion: {deleted_cookie}")
        
        # Delete all cookies
        driver.delete_all_cookies()
        remaining_cookies = driver.get_cookies()
        print(f"Cookies after delete_all: {len(remaining_cookies)}")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    cookies_handling() 