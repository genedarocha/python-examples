"""
11_action_chains.py
Intermediate example: Using ActionChains for complex user interactions.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def action_chains_demo():
    """Demonstrates ActionChains for mouse and keyboard interactions."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://www.google.com")
        
        # Create ActionChains object
        actions = ActionChains(driver)
        
        # Find search box
        search_box = driver.find_element(By.NAME, "q")
        
        # Perform complex actions
        actions.move_to_element(search_box).click().perform()
        actions.send_keys("Selenium ActionChains").perform()
        
        time.sleep(1)
        
        # Double click to select all text
        actions.double_click(search_box).perform()
        
        time.sleep(1)
        
        # Type new text
        actions.send_keys("Python Automation").perform()
        
        # Submit form
        actions.send_keys("\n").perform()  # Press Enter
        
        time.sleep(3)
        print("ActionChains demo completed!")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    action_chains_demo() 