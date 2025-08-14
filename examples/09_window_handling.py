"""
09_window_handling.py
Intermediate example: Handling multiple windows and tabs.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def window_handling():
    """Demonstrates handling multiple browser windows/tabs."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        # Open first page
        driver.get("https://www.google.com")
        original_window = driver.current_window_handle
        print(f"Original window: {driver.title}")
        
        # Open new tab using JavaScript
        driver.execute_script("window.open('https://www.python.org', '_blank');")
        
        # Wait for new window/tab
        time.sleep(2)
        
        # Get all window handles
        all_windows = driver.window_handles
        print(f"Total windows: {len(all_windows)}")
        
        # Switch to new window
        for window in all_windows:
            if window != original_window:
                driver.switch_to.window(window)
                break
        
        print(f"Switched to: {driver.title}")
        time.sleep(2)
        
        # Switch back to original window
        driver.switch_to.window(original_window)
        print(f"Back to: {driver.title}")
        
        # Close all windows except original
        for window in all_windows:
            if window != original_window:
                driver.switch_to.window(window)
                driver.close()
        
        # Switch back to original
        driver.switch_to.window(original_window)
        
    finally:
        driver.quit()

if __name__ == "__main__":
    window_handling() 