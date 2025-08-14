"""
13_alerts_handling.py
Intermediate example: Handling JavaScript alerts, confirms, and prompts.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def alerts_handling():
    """Demonstrates handling different types of JavaScript alerts."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        # Create HTML page with different alert types
        html_content = """
        <html>
        <body>
            <button onclick="alert('This is an alert!')">Alert</button>
            <button onclick="confirm('Do you confirm?')">Confirm</button>
            <button onclick="prompt('Enter your name:')">Prompt</button>
        </body>
        </html>
        """
        
        with open("temp_alerts.html", "w") as f:
            f.write(html_content)
        
        driver.get(f"file://{driver.execute_script('return window.location.pathname;').replace('/', '')}/temp_alerts.html")
        
        wait = WebDriverWait(driver, 10)
        
        # Handle simple alert
        alert_button = driver.find_element(By.XPATH, "//button[text()='Alert']")
        alert_button.click()
        
        alert = wait.until(EC.alert_is_present())
        print(f"Alert text: {alert.text}")
        alert.accept()  # Click OK
        
        time.sleep(1)
        
        # Handle confirm dialog
        confirm_button = driver.find_element(By.XPATH, "//button[text()='Confirm']")
        confirm_button.click()
        
        confirm = wait.until(EC.alert_is_present())
        print(f"Confirm text: {confirm.text}")
        confirm.dismiss()  # Click Cancel
        
        time.sleep(1)
        
        # Handle prompt dialog
        prompt_button = driver.find_element(By.XPATH, "//button[text()='Prompt']")
        prompt_button.click()
        
        prompt = wait.until(EC.alert_is_present())
        print(f"Prompt text: {prompt.text}")
        prompt.send_keys("Selenium User")
        prompt.accept()  # Click OK
        
        print("All alerts handled successfully!")
        
    finally:
        driver.quit()
        # Clean up temp file
        import os
        if os.path.exists("temp_alerts.html"):
            os.remove("temp_alerts.html")

if __name__ == "__main__":
    alerts_handling() 