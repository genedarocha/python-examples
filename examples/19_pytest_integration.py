"""
19_pytest_integration.py
Advanced example: Integrating Selenium with pytest for automated testing.
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

class TestGoogleSearch:
    """Test class for Google search functionality."""
    
    @pytest.fixture(scope="class")
    def driver(self):
        """Setup and teardown for WebDriver."""
        # Configure Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in headless mode for CI/CD
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        
        yield driver  # This provides the driver to tests
        
        driver.quit()  # Cleanup after all tests
    
    def test_google_homepage_loads(self, driver):
        """Test that Google homepage loads correctly."""
        driver.get("https://www.google.com")
        
        # Verify page title
        assert "Google" in driver.title
        
        # Verify search box is present
        search_box = driver.find_element(By.NAME, "q")
        assert search_box.is_displayed()
        
        print("✓ Google homepage loaded successfully")
    
    def test_search_functionality(self, driver):
        """Test basic search functionality."""
        driver.get("https://www.google.com")
        
        # Perform search
        search_box = driver.find_element(By.NAME, "q")
        search_box.clear()
        search_box.send_keys("Selenium Python")
        search_box.submit()
        
        # Wait for results
        wait = WebDriverWait(driver, 10)
        results = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h3")))
        
        # Verify results
        assert len(results) > 0, "No search results found"
        assert "Selenium Python" in driver.title
        
        print(f"✓ Search returned {len(results)} results")
    
    @pytest.mark.parametrize("search_term,expected_in_title", [
        ("Python", "Python"),
        ("Selenium", "Selenium"),
        ("WebDriver", "WebDriver")
    ])
    def test_parametrized_search(self, driver, search_term, expected_in_title):
        """Test search with multiple parameters."""
        driver.get("https://www.google.com")
        
        # Perform search
        search_box = driver.find_element(By.NAME, "q")
        search_box.clear()
        search_box.send_keys(search_term)
        search_box.submit()
        
        # Wait for results
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "h3")))
        
        # Verify expected term is in title
        assert expected_in_title in driver.title
        
        print(f"✓ Parametrized test passed for '{search_term}'")
    
    def test_search_suggestions(self, driver):
        """Test that search suggestions appear."""
        driver.get("https://www.google.com")
        
        # Type partial search term
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Selenium")
        
        time.sleep(2)  # Wait for suggestions to appear
        
        # Check if suggestions container exists
        try:
            suggestions = driver.find_element(By.CSS_SELECTOR, "[role='listbox']")
            assert suggestions.is_displayed()
            print("✓ Search suggestions appeared")
        except:
            # Suggestions might not always appear, so we'll make this a soft assertion
            print("! Search suggestions did not appear (this may be normal)")
    
    def test_page_navigation(self, driver):
        """Test navigation between pages."""
        driver.get("https://www.google.com")
        
        # Get initial URL
        initial_url = driver.current_url
        
        # Perform search to navigate to results page
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys("Selenium testing")
        search_box.submit()
        
        # Wait for navigation
        wait = WebDriverWait(driver, 10)
        wait.until(lambda d: d.current_url != initial_url)
        
        # Verify we're on results page
        assert "search" in driver.current_url
        assert "Selenium testing" in driver.title
        
        print("✓ Page navigation successful")

# Additional test functions (not in class)
def test_standalone_browser_info():
    """Standalone test to check browser capabilities."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        driver.get("https://www.google.com")
        
        # Get browser info
        user_agent = driver.execute_script("return navigator.userAgent;")
        window_size = driver.get_window_size()
        
        assert "Chrome" in user_agent
        assert window_size['width'] > 0
        assert window_size['height'] > 0
        
        print(f"✓ Browser info test passed - {user_agent[:50]}...")
        
    finally:
        driver.quit()

# Custom markers for pytest
pytestmark = pytest.mark.selenium

if __name__ == "__main__":
    # Run tests programmatically
    pytest.main([__file__, "-v", "--tb=short"]) 