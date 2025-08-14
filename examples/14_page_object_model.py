"""
14_page_object_model.py
Advanced example: Implementing Page Object Model (POM) pattern.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class GoogleHomePage:
    """Page Object for Google Home Page."""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
    # Locators
    SEARCH_BOX = (By.NAME, "q")
    SEARCH_BUTTON = (By.NAME, "btnK")
    
    def load(self):
        """Load the Google home page."""
        self.driver.get("https://www.google.com")
        return self
    
    def search(self, query):
        """Perform a search."""
        search_box = self.wait.until(EC.element_to_be_clickable(self.SEARCH_BOX))
        search_box.clear()
        search_box.send_keys(query)
        search_box.submit()
        return GoogleResultsPage(self.driver)

class GoogleResultsPage:
    """Page Object for Google Results Page."""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    # Locators
    RESULTS = (By.CSS_SELECTOR, "h3")
    SEARCH_BOX = (By.NAME, "q")
    
    def get_results_count(self):
        """Get number of search results."""
        results = self.wait.until(EC.presence_of_all_elements_located(self.RESULTS))
        return len(results)
    
    def get_first_result_text(self):
        """Get text of first search result."""
        first_result = self.wait.until(EC.presence_of_element_located(self.RESULTS))
        return first_result.text
    
    def search_again(self, query):
        """Perform another search from results page."""
        search_box = self.driver.find_element(*self.SEARCH_BOX)
        search_box.clear()
        search_box.send_keys(query)
        search_box.submit()
        return self

def page_object_model_demo():
    """Demonstrates Page Object Model pattern."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    
    try:
        # Use Page Objects
        home_page = GoogleHomePage(driver)
        home_page.load()
        
        # Perform search
        results_page = home_page.search("Selenium Python")
        
        # Get results info
        results_count = results_page.get_results_count()
        first_result = results_page.get_first_result_text()
        
        print(f"Found {results_count} results")
        print(f"First result: {first_result}")
        
        # Perform another search
        results_page.search_again("Page Object Model")
        new_results_count = results_page.get_results_count()
        
        print(f"New search found {new_results_count} results")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    page_object_model_demo() 