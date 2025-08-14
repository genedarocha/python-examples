"""
16_headless_browser.py
Advanced example: Running Selenium tests in headless mode.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def headless_browser_demo():
    """Demonstrates running Selenium in headless mode."""
    
    # Configure Chrome options for headless mode
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in headless mode
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")  # Set window size
    chrome_options.add_argument("--disable-gpu")  # Disable GPU acceleration
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        print("Running in headless mode (no browser window will appear)")
        
        # Navigate to Google
        driver.get("https://www.google.com")
        print(f"Page title: {driver.title}")
        
        # Perform search
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Headless browser testing")
        search_box.submit()
        
        time.sleep(3)
        
        # Get search results
        results = driver.find_elements(By.CSS_SELECTOR, "h3")
        print(f"Found {len(results)} search results")
        
        # Take screenshot (works in headless mode)
        driver.save_screenshot("headless_screenshot.png")
        print("Screenshot saved: headless_screenshot.png")
        
        # Get page source
        page_source_length = len(driver.page_source)
        print(f"Page source length: {page_source_length} characters")
        
        # Test JavaScript execution
        title_via_js = driver.execute_script("return document.title;")
        print(f"Title via JavaScript: {title_via_js}")
        
        print("Headless browser demo completed successfully!")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    headless_browser_demo() 