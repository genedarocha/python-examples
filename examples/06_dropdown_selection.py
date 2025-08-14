"""
06_dropdown_selection.py
Basic example: Selecting options from a dropdown menu.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def dropdown_selection():
    """Demonstrates dropdown selection."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        # Create a simple HTML page with dropdown
        html_content = """
        <html>
        <body>
            <select id="country">
                <option value="us">United States</option>
                <option value="ca">Canada</option>
                <option value="uk">United Kingdom</option>
                <option value="au">Australia</option>
            </select>
        </body>
        </html>
        """
        
        # Write HTML to a temporary file and open it
        with open("temp_dropdown.html", "w") as f:
            f.write(html_content)
        
        driver.get(f"file://{driver.execute_script('return window.location.pathname;').replace('/', '')}/temp_dropdown.html")
        
        # Find dropdown and select option
        dropdown = Select(driver.find_element(By.ID, "country"))
        
        # Select by visible text
        dropdown.select_by_visible_text("Canada")
        print(f"Selected: {dropdown.first_selected_option.text}")
        
        time.sleep(2)
        
    finally:
        driver.quit()
        # Clean up temp file
        import os
        if os.path.exists("temp_dropdown.html"):
            os.remove("temp_dropdown.html")

if __name__ == "__main__":
    dropdown_selection() 