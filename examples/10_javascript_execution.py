"""
10_javascript_execution.py
Intermediate example: Executing JavaScript code with Selenium.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def javascript_execution():
    """Demonstrates executing JavaScript code in the browser."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        driver.get("https://www.google.com")
        
        # Execute JavaScript to get page info
        title = driver.execute_script("return document.title;")
        url = driver.execute_script("return window.location.href;")
        
        print(f"Page title (via JS): {title}")
        print(f"Current URL (via JS): {url}")
        
        # Scroll to bottom of page
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
        
        # Scroll back to top
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(1)
        
        # Highlight an element using JavaScript
        search_box = driver.find_element(By.NAME, "q")
        driver.execute_script("arguments[0].style.border='3px solid red';", search_box)
        
        print("Search box highlighted!")
        time.sleep(2)
        
        # Get element properties via JavaScript
        element_info = driver.execute_script("""
            var element = arguments[0];
            return {
                tagName: element.tagName,
                id: element.id,
                className: element.className
            };
        """, search_box)
        
        print(f"Element info: {element_info}")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    javascript_execution() 